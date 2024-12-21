function isInside(x1, y1, x2, y2, x, y) {
  if (x >= x1 && x <= x2 && y >= y1 && y <= y2) return true;
  return false;
}

function check([x1, y1, x2, y2], [u1, v1, u2, v2]) {
  console.log(x1, y1, x2, y2, u1, v1, u2, v2);
  if (isInside(x1, y1, x2, y2, u1, v1)) return false;
  if (isInside(x1, y1, x2, y2, u2, v2)) return false;
  if (isInside(u1, v1, u2, v2, x1, y1)) return false;
  if (isInside(u1, v1, u2, v2, x2, y2)) return false;
  return true;
}

function AnimalZone(n, a) {
  let res = "No Overlap";
  for (i = 0; i < a.length; i++)
    for (j = i + 1; j < a.length; j++) {
      if (check(a[i], a[j]) === true) continue;
      res = "Overlap";
      break;
    }
  return res;
}

module.exports = AnimalZone;
