/**
 * Please don't change the function name, and module.exports so we can score the submission correctly
 */
function DecodingRomanNumerals(arg1) {
  const romanHash = {
    I: 1,
    V: 5,
    X: 10,
    L: 50,
    C: 100,
    D: 500,
    M: 1000,
  };
  // Type your code here ...
  let accumulator = 0;
  for (let i = 0; i < arg1.length; i++) {
      if (arg1[i] === "I" && arg1[i + 1] === "V") {
        accumulator += 4;
        i++;
      } else if (arg1[i] === "I" && arg1[i + 1] === "X") {
        accumulator += 9;
        i++;
      } else if (arg1[i] === "X" && arg1[i + 1] === "L") {
        accumulator += 40;
        i++;
      } else if (arg1[i] === "X" && arg1[i + 1] === "C") {
        accumulator += 90;
        i++;
      } else if (arg1[i] === "C" && arg1[i + 1] === "D") {
        accumulator += 400;
        i++;
      } else if (arg1[i] === "C" && arg1[i + 1] === "M") {
        accumulator += 900;
        i++;
      } else {
        accumulator += romanHash[arg1[i]];
      }
    }
    return accumulator;
}

module.exports = DecodingRomanNumerals;

