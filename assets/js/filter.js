// Hides the table rows that do not contain the typed text, and a table with its
// heading when no row of it is left. Without this script the tables show in
// full and the box stays hidden.
const box = document.querySelector(".name-filter");
const tables = [...document.querySelectorAll("main table")].map((table) => {
  const block = table.closest(".table-wrapper") ?? table;
  const before = block.previousElementSibling;
  return { block, heading: before?.tagName === "H2" ? before : null, rows: [...table.tBodies[0].rows] };
});
box.hidden = false;
box.addEventListener("input", () => {
  const want = box.value.trim().toLowerCase();
  for (const { block, heading, rows } of tables) {
    for (const row of rows) row.hidden = !row.textContent.toLowerCase().includes(want);
    block.hidden = rows.every((row) => row.hidden);
    if (heading) heading.hidden = block.hidden;
  }
});
