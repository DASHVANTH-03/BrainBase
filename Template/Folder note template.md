> [!note] Links
> ```dataview
> LIST "[[" + string(file.name) + "]]"
> FROM ""
> WHERE startswith(file.path, this.file.folder + "/") AND file.path != this.file.path
> SORT file.folder ASC, file.name ASC
> ```




> [!note] Links
<%*
const currentFolder = tp.file.folder(true);
const files = app.vault.getMarkdownFiles();
let links = "";

for (let file of files) {
    if (file.path.startsWith(currentFolder + "/") && file.path !== tp.file.path(true)) {
        links += `> - [[${file.basename}]]\n`;
    }
}

tR += links || "> - No files found.";
-%>



const currentFolder = dv.current().file.folder;
const pages = dv.pages(`"${currentFolder}"`)
    .where(p => p.file.path !== dv.current().file.path && p.file.path.startsWith(currentFolder + "/"));

let links = [];
for (let p of pages) {
    // This generates a real markdown wikilink dynamically
    links.push(`- [[${p.file.path}|${p.file.name}]]`);
}

if (links.length > 0) {
    dv.paragraph(links.join("\n"));
} else {
    dv.paragraph("- *No sub-files found.*");
}

