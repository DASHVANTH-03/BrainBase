const { Plugin, Notice, FileSystemAdapter } = require('obsidian');
const { exec } = require('child_process');

module.exports = class PDFSidecarPlugin extends Plugin {
    async onload() {
        this.addRibbonIcon('document', 'Generate PDF Sidecar', () => {
            this.generateSidecarForActiveFile();
        });

        this.addCommand({
            id: 'generate-pdf-sidecar',
            name: 'Generate AI Sidecar Note for Active PDF',
            callback: () => this.generateSidecarForActiveFile()
        });
    }

    generateSidecarForActiveFile() {
        const activeFile = this.app.workspace.getActiveFile();

        if (!activeFile) {
            new Notice('❌ No active file selected in Obsidian.');
            return;
        }

        if (activeFile.extension.toLowerCase() !== 'pdf') {
            new Notice('⚠️ Active file is not a PDF!');
            return;
        }

        const adapter = this.app.vault.adapter;
        if (!(adapter instanceof FileSystemAdapter)) {
            new Notice('❌ Plugin works on desktop only.');
            return;
        }

        const pdfFullPath = adapter.getFullPath(activeFile.path);

        const pythonPath = '/usr/bin/python3'; 
        const scriptPath = '/home/dashvanth/Documents/BrainBase/.obsidian/plugins/summerize-pdf/ai_tagger.py';

        const loadingNotice = new Notice(`⏳ Generating sidecar for: ${activeFile.name}...`, 0);

        const command = `"${pythonPath}" "${scriptPath}" "${pdfFullPath}"`;

        exec(command, (error, stdout, stderr) => {
            loadingNotice.hide();

            if (error) {
                new Notice(`❌ Failed to generate sidecar:\n${stderr || error.message}`, 8000);
            } else {
                new Notice(`✅ Sidecar note generated successfully for ${activeFile.basename}!`, 5000);
            }
        });
    }
};
