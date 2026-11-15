// Builds docs/guides/global-risk-contribute-guide.docx from the .md, so the two never drift.
// Needs the npm package docx: npm install docx, then
// node scripts/guides/build-guide-docx.js docs/guides/global-risk-contribute-guide.md docs/guides/global-risk-contribute-guide.docx
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType,
  ShadingType, BorderStyle, LevelFormat, AlignmentType, Footer, PageNumber,
} = require("docx");

const [, , source, target] = process.argv;
const lines = fs.readFileSync(source, "utf8").split(/\r?\n/);
const FONT = "Leelawadee UI";
const CODE = "Consolas";
const PAGE_WIDTH = 9026; // A4 minus 1" margins, in DXA

// Inline **bold** and `code`.
const runs = (text, base = {}) => {
  const out = [];
  const pattern = /(\*\*[^*]+\*\*|`[^`]+`)/g;
  let last = 0;
  let match;
  while ((match = pattern.exec(text))) {
    if (match.index > last) out.push(new TextRun({ text: text.slice(last, match.index), ...base }));
    const token = match[0];
    if (token.startsWith("**")) out.push(new TextRun({ text: token.slice(2, -2), bold: true, ...base }));
    else out.push(new TextRun({ text: token.slice(1, -1), font: CODE, size: 19, color: "1F4E79", ...base }));
    last = match.index + token.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
};

const border = { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF" };
const cellBorders = { top: border, bottom: border, left: border, right: border };

const table = (rows) => {
  const cols = rows[0].length;
  const widths = cols === 3 ? [2300, 2600, 4126] : cols === 2 ? [3600, 5426]
    : Array(cols).fill(Math.floor(PAGE_WIDTH / cols));
  return new Table({
    width: { size: PAGE_WIDTH, type: WidthType.DXA },
    columnWidths: widths,
    rows: rows.map((cells, r) => new TableRow({
      tableHeader: r === 0,
      children: cells.map((cell, c) => new TableCell({
        width: { size: widths[c], type: WidthType.DXA },
        borders: cellBorders,
        shading: r === 0 ? { type: ShadingType.CLEAR, color: "auto", fill: "DCE6F1" } : undefined,
        margins: { top: 60, bottom: 60, left: 100, right: 100 },
        children: [new Paragraph({ children: runs(cell, { size: 19, bold: r === 0 || undefined }) })],
      })),
    })),
  });
};

const children = [];
let paragraph = [];
let numberedList = 0;
const flush = () => {
  if (paragraph.length) children.push(new Paragraph({ children: runs(paragraph.join(" ")), spacing: { after: 120 } }));
  paragraph = [];
};

for (let i = 0; i < lines.length; i += 1) {
  const line = lines[i];
  if (line.startsWith("```")) {
    flush();
    const code = [];
    for (i += 1; i < lines.length && !lines[i].startsWith("```"); i += 1) code.push(lines[i]);
    code.forEach((text, n) => children.push(new Paragraph({
      children: [new TextRun({ text: text || " ", font: CODE, size: 18 })],
      shading: { type: ShadingType.CLEAR, color: "auto", fill: "F2F2F2" },
      indent: { left: 200, right: 200 },
      spacing: { after: n === code.length - 1 ? 160 : 0 },
    })));
  } else if (line.startsWith("|")) {
    flush();
    const rows = [];
    for (; i < lines.length && lines[i].startsWith("|"); i += 1) {
      const cells = lines[i].split("|").slice(1, -1).map((c) => c.trim());
      if (!cells.every((c) => /^:?-+:?$/.test(c))) rows.push(cells);
    }
    i -= 1;
    children.push(table(rows), new Paragraph({ children: [], spacing: { after: 80 } }));
  } else if (line.startsWith("# ")) {
    flush();
    children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun(line.slice(2))] }));
  } else if (line.startsWith("## ")) {
    flush();
    numberedList += 1;
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(line.slice(3))] }));
  } else if (line.startsWith("> ")) {
    flush();
    const quote = [];
    for (; i < lines.length && lines[i].startsWith(">"); i += 1) quote.push(lines[i].replace(/^>\s?/, ""));
    i -= 1;
    children.push(new Paragraph({
      children: runs(quote.join(" ")),
      shading: { type: ShadingType.CLEAR, color: "auto", fill: "FFF4E5" },
      border: { left: { style: BorderStyle.SINGLE, size: 18, color: "E8A33D", space: 8 } },
      indent: { left: 200 },
      spacing: { before: 80, after: 160 },
    }));
  } else if (/^- /.test(line)) {
    flush();
    let text = line.slice(2);
    while (i + 1 < lines.length && /^ {2}\S/.test(lines[i + 1])) text += ` ${lines[++i].trim()}`;
    children.push(new Paragraph({ numbering: { reference: "bullets", level: 0 }, children: runs(text), spacing: { after: 60 } }));
  } else if (/^\d+\. /.test(line)) {
    flush();
    let text = line.replace(/^\d+\. /, "");
    while (i + 1 < lines.length && /^ {3}\S/.test(lines[i + 1])) text += ` ${lines[++i].trim()}`;
    children.push(new Paragraph({ numbering: { reference: "steps", level: 0, instance: numberedList }, children: runs(text), spacing: { after: 60 } }));
  } else if (!line.trim()) {
    flush();
  } else {
    paragraph.push(line.trim());
  }
}
flush();

const doc = new Document({
  creator: "ADPC GRP team",
  title: "Sharing flood-preparedness data with the Global Risk Platform",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 40, bold: true, color: "1F3864" }, paragraph: { spacing: { after: 200 } } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true, color: "1F4E79" }, paragraph: { spacing: { before: 280, after: 120 }, outlineLevel: 0 } },
    ],
  },
  numbering: {
    config: [
      { reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
      { reference: "steps", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] },
    ],
  },
  sections: [{
    properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: "Global Risk contribution guide · page ", size: 16, color: "808080" }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "808080" })] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then((buffer) => fs.writeFileSync(target, buffer));
