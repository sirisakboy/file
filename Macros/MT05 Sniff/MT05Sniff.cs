
/*******************************************************************************
Macro script for HUD ECU Hacker - Sniff Terminal
Author: Elmü
Please open this file in Notepad++ to see the syntax highlighting.

This C# script can be used to sniff the flash upload to a Delphi MT05.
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

// ===============================================================================
//                     PUBLIC FUNCTIONS (called from HUD ECU Hacker)
// ===============================================================================

// This function is called when running the macro "MT05 Sniff".
// This function is called from the Macro thread.
public static void StartSniff(object[] Parameters)
{
    PrintTrace("Waiting for sniff data ...");
    
    // Here an endless loop is required that is aborted when the user clicks "Abort".
    while (!UserAborted())
    {
        Thread.Sleep(500);
    }
}

// This function is called when the Sniffer has received a complete packet (checksum must be correct).
// This function is called from the Sniffer thread.
// This function must return as fast as possible !
public static void OnSniffData(Packet RxPack)
{
    // The MT05 sends the response  "80 F1 11 04 ( 78 E0 00 00 ) DE"
    // after a routine has been started which changes the K-Line baudrate to 38400 baud.
    if (RxPack.Data.Matches(0x78, 0xE0, 0x00, 0x00))
    {
        ChangeKLineBaudrate(38400);
        return;
    }

    // The MT05 sends the response  "80 F1 11 02 ( 71 02 ) F7"
    // after a routine has been started which executes an ECU reset.
    if (RxPack.Data.Matches(0x71, 0x02))
    {
        ChangeKLineBaudrate(10400);
        return;
    }
}

