/**
 * Please don't change the function name, and module.exports so we can score the submission correctly
 */
function countofsmallernumbersafterself(a) {
  const b = [...a];
  let n = b.length;
  for (i = 0; i < n; i++) {
    let cnt = 0;
    for (j = i + 1; j < n; j++) if (b[i] > b[j]) cnt++;
    b[i] = cnt;
  }

  return b;
}


module.exports = countofsmallernumbersafterself;

