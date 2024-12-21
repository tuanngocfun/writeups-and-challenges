/**
 * Please don't change the function name, and module.exports so we can score the submission correctly
 */
function andProduct(l, r) {
  let res = l;
  for (i = l + 1; i <= r; i++) {
    res = res & i;
  }
  return res;
}

module.exports = andProduct;
