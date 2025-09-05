import subprocess

def converter_docx_para_pdf(docx_path):
    try:
        subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", docx_path], check=True)
        print("Conversão concluída com sucesso!")
    except subprocess.CalledProcessError as e:
        print("Erro na conversão:", e)

# Exemplo de uso
converter_docx_para_pdf("ContratoPromix.docx")
