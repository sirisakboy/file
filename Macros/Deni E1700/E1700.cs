
/*******************************************************************************
Macro script for HUD ECU Hacker - CAN Raw Terminal
Author: Elmü
Please open this file in Notepad++ to see the syntax highlighting.

This C# script captures the calibration data sent from a DENI software over
an UsbCAN adapter to the E1700 ECU and writes the calibration data into an XML file.

Each packet has the fomat: 03 TT CC D1 D2 D3 D4 D5 where
03 = Command 'Write Calibration Table'
TT = table number
CC = counter, starting at 1 for each table
D1 .. D5 = 5 data bytes

The CAN Raw traffic looks like this:
101: 03 11 01 2F 01 15 01 00    Command
102: 03 11 01 2F 01 15 01 00    Response
101: 03 11 02 01 EE 00 DE 00    Command
102: 03 11 02 01 EE 00 DE 00    Response
101: 03 11 03 D0 00 C4 00 B9    Command
102: 03 11 03 D0 00 C4 00 B9    Response
101: 03 11 04 00 AF 00 A6 00    Command
102: 03 11 04 00 AF 00 A6 00    Response
101: 03 11 05 9E 00 97 00 90    Command
102: 03 11 05 9E 00 97 00 90    Response
etc...

The resulting XML file contains the calibration data as Base64 encoded string.
<Xml>
<Table ID="11" Data="LwEVAQAB7gDeANAAxAC5AK8ApgCeAJcAkAAAAAAA0ci...."
.....
</Xml>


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

// This function is called when running the macro "Capture E1700 Calibrations".
// The user can enter the NewFile in the CAN Raw Terminal.
public static void CaptureCalibrations(object[] Parameters)
{
    string NewFile  = (string)Parameters[0];
    int LastTable   = 0;
    int LastCounter = 0;
    Stopwatch Watch = new Stopwatch();
    StringBuilder XmlData = new StringBuilder();
    List<byte>  TableData = new List<byte>();
    XmlData.AppendLine("<Xml>");

    PrintTrace("Waiting for calibration data....");
    while (true)
    {
        if (UserAborted()) return;

        Packet Pack = ReceivePacket(500, false);

        if (Pack == null          || // Timeout
            Pack.b29Bit           || // The ECU uses 11 bit ID's
            Pack.CanID != 0x102   || // Response ID
            Pack.Data.Length != 8 || // All packets have always 8 data bytes
            Pack.Data[0]     != 3)   // Command 'Write Calibration Table'
        {
            if (Watch.ElapsedMilliseconds > 1000)
                break; // no more calibration data within 1 second --> flash upload has finished.
            else
                continue;
        }

        // Start the Stopwatch if at least one valid packet has been received.
        Watch.Restart();

        int CurTable   = Pack.Data[1];
        int CurCounter = Pack.Data[2];

        // 103: 19 00 00 00 00 00 00 00   ECU requests keep alive (every 2000 ms)
        // 101: 03 98 0F BE 00 D5 00 FA   this command i ignored by the ECU
        // 101: 19 00 00 00 00 00 00 00   send keep alive to ECU
        // 102: 03 00 00 00 00 00 00 00   <=== BUG: ECU sends corrupt packet!
        // 101: 03 98 0F BE 00 D5 00 FA   repeat command
        // 102: 03 98 0F BE 00 D5 00 FA   correct response
        if (CurTable == 0 || CurCounter == 0)
        {
            PrintTrace("The buggy chinese ECU has sent an invalid packet!");
            continue;
        }

        if (LastTable != CurTable)
        {
            if (TableData.Count > 0)
                XmlData.AppendFormat("<Table ID=\"{0}\" Data=\"{1}\"/>\r\n", LastTable, Convert.ToBase64String(TableData.ToArray()));

            TableData.Clear();
            LastTable   = CurTable;
            LastCounter = 1;
        }

        // The counter helps to verify that the data transfer is sane.
        if (CurCounter != LastCounter)
            throw new Exception("Corrupt data captured.");

        LastCounter ++;

        // Store Data bytes 3...7
        for (int D=3; D<8; D++)
        {
            TableData.Add(Pack.Data[D]);
        }
    }

    if (TableData.Count > 0)
        XmlData.AppendFormat("<Table ID=\"{0}\" Data=\"{1}\"/>\r\n", LastTable, Convert.ToBase64String(TableData.ToArray()));

    XmlData.AppendLine("</Xml>");
    File.WriteAllText(NewFile, XmlData.ToString());

    PrintTrace("XML data saved to " + NewFile);
}
