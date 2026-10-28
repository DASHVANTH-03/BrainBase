const pages = dv.pages(`"${dv.current().file.folder}"`)
    .where(p => p.file.path !== dv.current().file.path && p.file.path.startsWith(dv.current().file.folder + "/"));

// This loops through and outputs literal [[wikilinks]] that the Graph View loves
for (let p of pages) {
    dv.paragraph(`- [[${p.file.path}|${p.file.name}]]`);
}


