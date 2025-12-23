Crustacean Calibration
======================
Part 1
------
The elves have procured a simple [Turing machine](https://en.wikipedia.org/wiki/Turing_machine) from some [lobsters](https://www.youtube.com/watch?v=9chdp8izEtk) (the ==FUNK-I-CRAB==) to help them solve the problems they keep running into. They've loaded a test program to calibrate it, but have lost the manual and need your help to figure out the expected output of the program. 

The device's **memory** consists of an infinite strip of tape divided into cells that contain one number each, all initially 0. The device can access one cell at a time; this cell is called the **active cell**. The device's **program** is stored separately from its memory. The device carries out each of the program's instructions in order. There are seven different kinds of instruction:
* ==+== adds 1 to the active cell.
* ==-== subtracts 1 from the active cell.
* ==<== makes the cell to the left of the active cell become the active cell.
* ==>== makes the cell to the right of the active cell become the active cell.
* ==\[== checks if the active cell is exactly 0, and if it is, jumps ahead in the program to the instruction immediately following the matching ==\]==.
* ==\]== jumps backwards in the program to the matching ==\[==.
* ==.== displays the value of the active cell.

For example, the program ==++\[-<+++>\]<.== does the following:
* ==++== increments the active cell twice, from 0 to 2.
* ==\[== does not jump, since the active cell is not 0.
  * ==-== decrements the active cell from 2 to 1.
  * ==<== sets the adjacent cell to be the active cell.
  * ==+++== increments that cell from 0 to 3.
  * ==>== sets the active cell to the original active cell.
  * ==\]== jumps back to the ==\[== instruction.
* Since the active cell is still not 0, the instructions within ==\[== and ==\]== get carried out one more time, increasing the value in the adjacent cell from 3 to 6.
* The active cell is now 0, so the ==\[== makes the program jump to the instruction following ==\]==.
* ==<== sets the active cell to the cell containing 6.
* Finally, the ==.== displays the 6.

Of course, the calibration program (your puzzle input) is somewhat longer than the example above:

> `++++++++++++>+<[->[->++<]>[-<+>]<<]>.>++++[->+++++<]>>+<[->[->+++<]>[-<+>]<<]>[-<<+>>]<<<[->[->+>+<<]>[-<+>]<<]>>>.`

What is the first number the calibration program should output?

**Solution:** !>4096

Part 2
------
What is the second number the calibration program should output? (The elves suspect that this number will be very large.)

**Solution:** !>14281868906496

[Original URI](https://rentry.co/crustacean-calibration)