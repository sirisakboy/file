
/*******************************************************************************
Macro script for HUD ECU Hacker - Emulator - Delphi MT05.2
Author: Elmü
Please open this file in Notepad++ to see the syntax highlighting.

This C# script creates the reponse packet(s) for special commands from the scantool.

IMPORTANT: This macro must be registered in the Emulator XML file:
<Xml Version="1" EcuModel="Delphi MT05.2" MacroFile="Flashing.cs" >
Read the help file, chapter "Macros".

NOTE:
Normally the Emulator does not need a macro file as all responses are defined in the Emulator XML file.
You only need a macro if you have to handle complex responses (for example transfer flash data, data slewing).

*******************************************************************************/

// Here you can define which BIN file in "...\ECU\MT05\FlashMemory" is sent in a flash download.
const String FLASH_FILE  = "Regal Raptor 350 (2 cylinder).bin";

// ===============================================================================
//                            INTERNAL CLASS Packet
// ===============================================================================

// ATTENTION:
// In case of the CAN Raw protocol the Packet contains one entire CAN frame.
// In case of the Honda   protocol the Packet contains all bytes except the length byte and checksum.
// In case of any other   protocol the Packet contains only the payload bytes (no header, no checksum).
// In case of a K-Line connection Packet.b29Bit and Packet.CanID are ignored.

public class Packet
{
    public int    CanID;  // the CAN bus ID (11 bit or 29 bite)
    public bool   b29Bit; // true --> ID is 29 bit, false --> ID is 11 bit.
    public byte[] Data;   // the data bytes (mostly 8 bytes)

    // Constructor
    public Packet(int p_CanID, bool p_b29Bit, params byte[] p_Data)
    {
        b29Bit = p_b29Bit;
        CanID  = p_CanID;
        Data   = p_Data;
    }
}

// ===============================================================================
//                     PUBLIC FUNCTION (called from HUD ECU Hacker)
// ===============================================================================

// This function is called when the Emulator receives a command from the scantool
// and the response is not defined or disabled in the Emulator XML file.
// If this function returns one or multiple Tx packets, they will be sent to the scantool as ECU response.
// If this function returns null, the Emulator will send a failure code in case of ISO14230 or ISO15765 or no response otherwise.
// If this function returns an empty array of Packet[], the Emulator will not send a response.
public static Packet[] OnPacketReceived(Packet RxPack)
{
    // This script is written for K-Line so only the data bytes of the Packet are needed.
    List<byte> TxPayload = ExecuteCommand(RxPack.Data);
    if (TxPayload == null)
        return null; // command not supported

    Packet TxPacket = new Packet(0, false, TxPayload.ToArray());
    return new Packet[]{ TxPacket };
}

// ===============================================================================
//                        PRIVATE STUFF (internal use)
// ===============================================================================

const int FLASH_START = 0xC00000;  // Address of Flash memory
//        FLASH_SIZE  = Size depends on ECU model
const int SRAM_START  = 0xE00000;  // Address of SRAM memory
const int SRAM_SIZE   = 0x001800;  // 6 kB

const byte SUBFUNCTION_NOT_SUPPORTED = 0x12; // failure code for invalid parameter
const byte REQUEST_OUT_OF_RANGE      = 0x31; // failure code for invalid address

// This buffer simulates the 6kB SRAM of the ECU (address 0xE00000)
static byte[] mRAM = new byte[SRAM_SIZE];

// This buffer contains the binary flash data (address 0xC00000)
static byte[] mFlash = null;

// Simulate an error twice during flash upload by not respoding
static int mUploadErrors = 2;

private static List<byte> ExecuteCommand(byte[] RxPayload)
{
    byte FailureCode = 0;
    List<byte> TxPayload = new List<byte>();

    // Read the BIN file once into the buffer mFlash
    // Flash Size (mFlash.Length) is 256 kB for MT05.2  or  128 kB for MT05
    if (mFlash == null)
    {
        string InstallDir = Path.GetDirectoryName(Application.ExecutablePath);
        string FlashFile  = InstallDir + @"\ECU\MT05\FlashMemory\" + FLASH_FILE;
        if (!File.Exists(FlashFile))
            throw new Exception("The file does not exist: " + FlashFile);
        mFlash = File.ReadAllBytes(FlashFile);
    }

    // Command 'Start Routine 01 by Local Id' --> Erase flash
    if (RxPayload.StartsWith(0x31, 0x01))
    {
        // 80 11 F1 08 ( 31 01 C0 50 00 C0 B0 00 ) 3C
        // 80 F1 11 03 ( 71 01 00 ) F7

        // Erase flash memory takes up to 5 seconds --> simulate a delay
        Thread.Sleep(5000);

        TxPayload.Add(0x71);
        TxPayload.Add(0x01);
        TxPayload.Add(0x00);
        return TxPayload;
    }
    
    // Increase baudrate after starting the loader routine in the ECU.
    if (RxPayload.Matches(0x38, 0xE0, 0x00, 0x00))
    {
        // The baudrate will be changed AFTER sending the TxPayload to the ECU.
        ChangeKLineBaudrate(38400);
        
        TxPayload.AddRange(RxPayload);
        TxPayload[0] |= 0x40; // 38 --> 78
        return TxPayload;
    }
    
    // Revert baudrate after executing the ECU reset
    if (RxPayload.Matches(0x31, 0x02))
    {
        // The baudrate will be changed AFTER sending the TxPayload to the ECU.
        ChangeKLineBaudrate(10400);
        
        TxPayload.AddRange(RxPayload);
        TxPayload[0] |= 0x40; // 31 --> 71
        return TxPayload;
    }

    // Command 'Write Memory by Address'
    if (RxPayload.StartsWith(0x3D))
    {
        byte AddrHi    = RxPayload[1];
        byte AddrMid   = RxPayload[2];
        byte AddrLo    = RxPayload[3];
        int  ByteCount = RxPayload[4];
        int  Address   = (AddrHi << 16) | (AddrMid << 8) | AddrLo;

        // build response packet
        TxPayload.Add(0x7D);
        TxPayload.Add(AddrHi);
        TxPayload.Add(AddrMid);
        TxPayload.Add(AddrLo);

        // Write SRAM (store the loader code)
        // 80 11 F1 09 ( 3D E0 00 00 04 D4 13 B7 C7 ) 11
        // 80 F1 11 04 ( 7D E0 00 00 ) E3
        if (Address >= SRAM_START && Address + ByteCount <= SRAM_START + SRAM_SIZE)
        {
            int Offset = Address - SRAM_START;
            for (int B=0; B<ByteCount; B++)
            {
                // Simulate writing to RAM by storing the bytes into a buffer
                mRAM[Offset + B] = RxPayload[5 + B];
            }
            return TxPayload;
        }

        // Write Flash
        // 80 11 F1 84 ( 3D C0 50 00 4D 39 35 34 5F 56 ........ ) 4C
        // 80 F1 11 04 ( 7D C0 50 00 ) 13
        if (Address >= FLASH_START && Address + ByteCount <= FLASH_START + mFlash.Length)
        {
            // Simulate an upload error twice.
            // Returning an empty List here results in not responding to the scantool.
            // The ECU does not respond if it has received a command with an invalid checksum (K-Line transfer error).
            if (Address > FLASH_START + 0x6000 && mUploadErrors > 0)
            {
                mUploadErrors --;
                PrintTrace("Simulating an upload error ...");
                TxPayload.Clear();
            }

            // the data bytes written to the flash memory are ignored here.
            return TxPayload;
        }

        FailureCode = REQUEST_OUT_OF_RANGE;
    }

    // Command 'Read Memory by Address'
    if (RxPayload.StartsWith(0x23))
    {
        int Address   = (RxPayload[1] << 16) | (RxPayload[2] << 8) | RxPayload[3];
        int ByteCount = RxPayload[4];

        // build response packet
        TxPayload.Add(0x63);

        // Read SRAM
        // 80 11 F1 05 ( 23 E0 00 00 04 ) 8E
        // 80 F1 11 05 ( 63 D4 13 B7 C7 ) 4F
        if (Address >= SRAM_START && Address + ByteCount <= SRAM_START + SRAM_SIZE)
        {
            int Offset = Address - SRAM_START;
            for (int B=0; B<ByteCount; B++)
            {
                // Simulate reading from RAM by reading the bytes from a buffer
                TxPayload.Add(mRAM[Offset + B]);
            }
            return TxPayload;
        }

        // Read Flash
        // 80 11 F1 05 ( 23 C0 3F 09 08 ) BA
        // 80 F1 11 09 ( 63 37 31 34 30 30 30 35 39 ) 88
        if (Address >= FLASH_START && Address + ByteCount <= FLASH_START + mFlash.Length)
        {
            int Offset = Address - FLASH_START;
            for (int B=0; B<ByteCount; B++)
            {
                TxPayload.Add(mFlash[Offset + B]);
            }
            return TxPayload;
        }

        FailureCode = REQUEST_OUT_OF_RANGE;
    }

    // Command 'IO Control by Local Id' (Data Slewing)
    if (RxPayload.StartsWith(0x30))
    {
        // Turn off slew value
        // 83 11 F1 ( 30 ID 00 ) 3B
        // 83 F1 11 ( 70 ID 00 ) 7B
        if (RxPayload.Length == 3 && RxPayload[2] == 0)
        {
            TxPayload.Add(0x70);
            TxPayload.Add(RxPayload[1]);
            TxPayload.Add(0x00);
            return TxPayload;
        }

        // Set absolute Slew value
        // 85 11 F1 ( 30 ID 07 Hi Lo ) AD
        // 84 F1 11 ( 70 ID 07 00 ) 83
        // Set delta Slew value
        // 85 11 F1 ( 30 ID 80 Hi Lo ) 26
        // 84 F1 11 ( 70 ID 80 00 ) FC
        if (RxPayload.Length == 5 && (RxPayload[2] == 0x07 || RxPayload[2] == 0x80))
        {
            TxPayload.Add(0x70);
            TxPayload.Add(RxPayload[1]);
            TxPayload.Add(RxPayload[2]);
            TxPayload.Add(0x00);
            return TxPayload;
        }

        FailureCode = SUBFUNCTION_NOT_SUPPORTED;
    }

    // Send error to scantool
    if (FailureCode > 0)
    {
        TxPayload.Clear();
        TxPayload.Add(0x7F);         // Failure
        TxPayload.Add(RxPayload[0]); // Command
        TxPayload.Add(FailureCode);  // Error code
        return TxPayload;
    }

    // return null --> Emulator returns failure code.
    return null;
}

