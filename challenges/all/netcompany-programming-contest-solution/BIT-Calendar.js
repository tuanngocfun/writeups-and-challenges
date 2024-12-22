const getWeekday = (s) => {
  const [dd, mm, yyyy] = s.split("/"),
    date = new Date(yyyy, mm - 1, dd);
  if (date.getDay() === 0) return 6;
  return date.getDay() - 1;
};

function BITCalendar(a, d) {
  d = getWeekday(d);
  const res = [];
  for (x of a) {
    let ok = true;
    for (i = 1; i <= 3; i++) {
      if (x[i][d] === "0") {
        ok = false;
        break;
      }
    }
    if (ok) res.push(x[0]);
  }

  if (res.length === 0) return "None";
  let s = "";
  for (i = 0; i < res.length - 1; i++) s += res[i] + ",";
  s += res[res.length - 1];
  return s;
}

module.exports = BITCalendar;

