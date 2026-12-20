
/*******************************************************************************
Macro script for HUD ECU Hacker - Sniff Terminal
Author: Elmü
Please open this file in Notepad++ to see the syntax highlighting.

This C# script captures the sniff packets to the ECU of a Honda CB500 motorbike.
When the commands is sent which changes the K-Line baudrate, the sniff baudrate of HUD ECU Hacker is adapted.
The sniffed flash data is written to a BIN file.

IMPORTANT: This macro script must be registered in Macros.xml
Read the help file, chapter "Macros".

*******************************************************************************/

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

// member variables
static Stopwatch mWatch = new Stopwatch();

// ===============================================================================
//                     PUBLIC FUNCTIONS (called from HUD ECU Hacker)
// ===============================================================================

// This function is called when running the macro "Honda Sniffing".
// Macro execution is finished when no data is received for more than 2 seconds.
// This function is called from the Macro thread.
public static void StartSniff(object[] Parameters)
{
    // ATTENTION: The Stopwatch must NOT be started here!

    PrintTrace("Waiting for Sniff data....");

    while (!UserAborted())
    {
        if (mWatch.ElapsedMilliseconds > 2000)
        {
            PrintTrace("No data traffic for 2 seconds --> Exit macro.");
            break;
        }

        Thread.Sleep(250);
    }
}

// This function is called when the Sniffer has received a complete packet (checksum must be correct).
// This function is called from the Sniffer thread.
// This function must return as fast as possible !
public static void OnSniffData(Packet RxPack)
{
    if (mWatch.IsRunning)
        mWatch.Restart();

    // After the response A0 00 the ECU of the Honda CB500 has switched to 62500 baud:
    // Command:  7C 06 ( 00 A0 02 ) DC
    // Response: 0C 05 ( A0 00 ) 4F
    if (RxPack.Data.Matches(0x0C, 0xA0, 0x00))
    {
        ChangeKLineBaudrate(62500);
        return;
    }
    
    int Command7C = 0;
    if (RxPack.Data.Length >= 3 && RxPack.Data[0] == 0x7C)
    {
        Command7C = (RxPack.Data[1] << 8) | RxPack.Data[2];
    }
    
    // These commands are sent after the flash upload has finished:
    // Command: 7C 05 ( 00 08 ) 77 --> Response: 0C 05 ( 08 00 ) E7
    // Command: 7C 05 ( 00 09 ) 76 --> Response: 0C 05 ( 09 00 ) E6
    // Command: 7C 05 ( 00 0A ) 75 --> Response: 0C 05 ( 0A 00 ) E5
    switch (Command7C)
    {
        case 0x0008:
        case 0x0009:
        case 0x000A:
            mWatch.Start();
            return;
    }   
}
