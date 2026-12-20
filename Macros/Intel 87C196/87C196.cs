
/*******************************************************************************
Macro script for HUD ECU Hacker - RS232 Terminal
Author: Elmü
Please open this file in Notepad++ to see the syntax highlighting.

This C# script reads / writes the PROM or RAM of the Intel 87C196 processor family.
You must connect a FTDI breakout board to the TXD and RXD pins of the processor.

IMPORTANT: This macro script must be registered in Macros.xml
Read the help file, chapter "Macros".

*******************************************************************************/

// ===============================================================================
//                                RISM COMMANDS
// ===============================================================================

// The following are the RISM commands that can be sent to the processor over the Rx pin at 9600 baud.
// See "8XC196Kx, 8XC196Jx, 87C196CA Microcontroller Family User’s Manual.pdf" page 16-36.

// Sets the DLE flag in bit 0 of the MODE register (57H) to tell the RISM that the next byte
// on the serial port is data that should be loaded into the DATA register (58H).
// This is not needed if the next byte is greater than 0x1F, which is always recognized as Data.
// The flag is cleared as soon as the byte is read.
const byte CMD_SET_DLE_FLAG = 0x00;

// Transmits the low byte of the DATA register to the serial port through the CHAR register,
// shifts the DATA register right by one byte, and increments ADDR by one.
const byte CMD_TRANSMIT = 0x02;

// Puts the contents of the (byte) memory address pointed to by the ADDR register into the low byte of the DATA register.
const byte CMD_READ_BYTE = 0x04;

// Puts the contents of the (word) memory address pointed to by the ADDR register into the low word of the DATA register.
const byte CMD_READ_WORD = 0x05;

// Puts the low byte of the DATA register into the memory address pointed to by the ADDR register and increments ADDR by one.
const byte CMD_WRITE_BYTE = 0x07;

// Puts the low word of the DATA register into the memory address pointed to by the ADDR register and increments ADDR by two.
const byte CMD_WRITE_WORD = 0x08;

// Puts the low word of the DATA register into the ADDR register.
const byte CMD_DATA_TO_ADDR = 0x0A;

// Puts the word from the memory address pointed to by the ADDR register into the ADDR register.
const byte CMD_INDIRECT = 0x0B;

// PUSHes the user PC, PSW, and WSR onto the stack and starts your program from the location contained in the user PC.
// The RISM PC, PSW, and WSR will also be in the stack, so allow enough room on the stack for all six words.
// Your program must not directly alter memory locations 56H–5CH; the RISM uses these locations if your program reads from
// or writes to any memory. You can interrogate memory locations while your program is running.
// The RISM interrupts your program to process the command, then returns execution to your program.
const byte CMD_GO = 0x12;

// Stops executing your program, POPs the user PC, PSW, and WSR from the stack, and PUSHes the RISM PC, PSW, and WSR
// back onto the stack. The RISM PC contains the location of the Monitor_Pause routine, so the RISM returns to Monitor_Pause.
const byte CMD_HALT = 0x13;

// Loads a value into the DATA register. This value indicates the status of your program:
// 00 = halted, 01 = running, 02 = trapped
const byte CMD_REPORT = 0x14;

// The processor needs SET_DLE_FLAG to distinguish if the bytes from 0x00 to 0x1F are Data or Command.
// Any byte higher than 0x1F is always recognized as Data.
const byte CMD_LAST = 0x1F;

// ===============================================================================
//                                 REGISTERS
// ===============================================================================

// The following are the registers which are needed to execute code that has been loaded into in RAM.
// See "8XC196Kx, 8XC196Jx, 87C196CA Microcontroller Family User’s Manual.pdf" page 16-35.

// not used:
// CHAR register = 0x0056  (1 byte)
// MODE register = 0x0057  (1 byte)
// DATA register = 0x0058  (4 bytes)
// ADDR register = 0x005C  (2 bytes)

// The "Program Counter" register (2 bytes) defines where to start code execution with CMD_GO.
// The default value is 0x2080.
const int REG_PC  = 0x005E;

// The "Window Selection Register" (1 byte) maps RAM in 32 byte, 64 byte or 128 blocks.
// The default value is 0x1000. See page 4-15 and page C-80.
const int REG_WSR = 0x0060;

// The "Processor Status Word" register (2 bytes) contains flags like Zero, Carry, Overflow, Negative,...
// The default value is 0x0200. See page C-58.
const int REG_PSW = 0x0062;

// The "Serial Port - Programming Pulse Width" register (2 bytes) must be set before programming the PROM with 12.5 Volt.
// The default value is 0x80FF. It must be set according to the processor clock. See page 16-8.
const int REG_SP_PPW = 0x221C;

// ===============================================================================
//                     PUBLIC FUNCTIONS (called from HUD ECU Hacker)
// ===============================================================================

// This function is called when running the macro "Read 87C196 Memory".
// All bytes from FirstAddr to LastAddr will be read from processor memory and written to NewFile.
// The user can enter the addresses and the filename in the RS232 Terminal.
public static void ReadMemory(object[] Parameters)
{
    // The following parameters must be defined in Macros.xml
    int    FirstAddr = (int)   Parameters[0];
    int    LastAddr  = (int)   Parameters[1];
    string NewFile   = (string)Parameters[2];

    if (LastAddr <= FirstAddr || LastAddr > 0xFFFF)
        throw new Exception("Enter valid hexadecimal addresses");

    // Store the start address in the ADDR register
    PrintTrace("Set first address 0x" + FirstAddr.ToString("X4"));
    SendCommand(CMD_DATA_TO_ADDR, FirstAddr);

    // This List stores the data received from the processor
    List<byte> MemoryData = new List<byte>();

    for (int Address = FirstAddr; Address <= LastAddr; Address ++)
    {
        PrintTrace("Read at address 0x" + Address.ToString("X4"));

        // ATTENTION: The processor is very slow. Do not use CMD_READ_WORD + CMD_TRANSMIT + CMD_TRANSMIT here. It does not work.
        WritePort(CMD_READ_BYTE, // 04: Tell the processor to read one byte from memory
                  CMD_TRANSMIT); // 02: Tell the processor to send the byte over it's Tx pin

        // Read 1 byte from the COM port. If it is not received within 500 ms, throw a Timeout exception.
        byte[] RxData = ReadPort(1, 500, true);

        // Store the received byte in the List
        MemoryData.Add(RxData[0]);

        // If the user has clicked the button 'Abort' --> abort the macro
        if (UserAborted()) return;
    }

    File.WriteAllBytes(NewFile, MemoryData.ToArray());

    PrintTrace(MemoryData.Count + " bytes saved to " + NewFile);
}

// -------------------------------

// This function is called when running the macro "Write 87C196 Memory".
// All bytes in the existing file ExistFile will be stored in the processor memory.
// The user can enter the start address and select the file in the RS232 Terminal.
// IMPORTANT:
// This function has been designed to write into RAM.
// If you want to write into PROM you must apply +12,5 Volt, define the Programming Pulse Width and respect the correct timing.
// Thoroughly read the processor documentation and add the missing code here!
public static void WriteMemory(object[] Parameters)
{
    // The following parameters must be defined in Macros.xml
    int    StartAddr   = (int)   Parameters[0];
    string ExistFile   = (string)Parameters[1];
    bool   ExecuteCode = (bool)  Parameters[2];

    byte[] MemoryData = File.ReadAllBytes(ExistFile);
    PrintTrace(MemoryData.Length + " bytes loaded from " + ExistFile);

    if ((MemoryData.Length & 1) != 0)
        throw new Exception("For speed optimization this macro writes 2 bytes at once. Please specify a file with an even byte count.");

    PrintTrace("Set start address 0x" + StartAddr.ToString("X4"));
    SendCommand(CMD_DATA_TO_ADDR, StartAddr);

    for (int Offset = 0; Offset < MemoryData.Length; Offset += 2)
    {
        int Address = StartAddr + Offset;
        PrintTrace("Write 2 bytes to address 0x" + Address.ToString("X4"));
        SendCommand(CMD_WRITE_WORD, MemoryData[Offset], MemoryData[Offset + 1]);

        // Is this correct?
        Sleep(2);

        // If the user has clicked the button 'Abort' --> abort the macro
        if (UserAborted()) return;
    }

    if (ExecuteCode)
        RunCode(StartAddr);
}

// -------------------------------

// This function is called when running the macro "Exceute 87C196 Code".
// The user can enter the start address in the RS232 Terminal.
public static void ExecuteCode(object[] Parameters)
{
    // The following parameter must be defined in Macros.xml
    int StartAddr = (int)Parameters[0];

    RunCode(StartAddr);
}

// ===============================================================================
//               PRIVATE FUNCTIONS (used internally in this macro)
// ===============================================================================

private static void RunCode(int StartAddr)
{
    // Store address of Program Counter in the ADDR register
    PrintTrace("Set address of Program Counter");
    SendCommand(CMD_DATA_TO_ADDR, REG_PC);

    // Store the Start Address in the Program Counter
    PrintTrace("Write start address 0x" + StartAddr.ToString("X4"));
    SendCommand(CMD_WRITE_WORD, StartAddr);

    // Run the code
    PrintTrace("Execute code");
    WritePort(CMD_GO);
}

// Send a Command with one Data Word.
private static void SendCommand(byte Command, int Word)
{
    if (Word < 0 || Word > 0xFFFF)
        throw new Exception("Invalid data");

    SendCommand(Command, (byte)(Word >> 8), (byte)Word);
}

// Send a Command with two Data bytes.
// ATTENTION: Intel is very inconsistent!
// When receiving a word from the processor the LOW  byte is received first.
// When  sending  a word  to  the processor the HIGH byte must be sent first.
// As the baudrate is very slow, SET_DLE_FLAG is only sent if required for speed optimization.
private static void SendCommand(byte Command, byte ByteHigh, byte ByteLow)
{
    List<byte> Packet = new List<byte>();

    // Send the HIGH byte to the DATA register
    // Tell the processor that the next byte is data. This is not required if ByteHigh > 0x1F.
    if (ByteHigh <= CMD_LAST) Packet.Add(CMD_SET_DLE_FLAG);
    Packet.Add(ByteHigh);

    // Send the LOW byte to the DATA register
    // Tell the processor that the next byte is data. This is not required if ByteLow > 0x1F.
    if (ByteLow <= CMD_LAST) Packet.Add(CMD_SET_DLE_FLAG);
    Packet.Add(ByteLow);

    // Execute the command
    Packet.Add(Command);

    // Send the packet to the COM port (between 3 and 5 bytes)
    WritePort(Packet.ToArray());
}
