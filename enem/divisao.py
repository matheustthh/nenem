from pdf2image import convert_to_path
import os

pdf_path= "enem2024.pdf"
output_folder = "Imagens"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

resolucao_dpi = 300

print(f"Convertendo '{pdf_path}' para imagens com resolução '{resolucao_dpi} DPI")

try:
    images = convert_to_path(
        pdf_path,
        dpi=resolucao_dpi,
        output_folder=output_folder,
        format="png",
        paths_only=False,
    )

    for i, image in enumerate(images):
        image_filename = os.path.join(output_folder, f"pagina_enem_{i+1}.png")
        image.save(image_filename)
        print(f"\n Conversão concluida! As imagens foram salvas na opasta {output_folder}")

except Exception as e:
    print(f"Ocorreu um erro durante a conversão: {e}")
    print("verifique se o poppler esta instalado")