"""
Script para redimensionar TODAS las imágenes WhatsApp del carrusel
Redimensiona todas las imágenes a 800x350px para carrusel completo
"""

from PIL import Image
import os
import glob

# Configuración
IMAGES_PATH = r"C:\Users\DELL\OneDrive\Escritorio\PROYECTO KAI JAVA\SRC\MAIN\webapp\images"
OUTPUT_PATH = r"C:\Users\DELL\OneDrive\Escritorio\PROYECTO KAI JAVA\SRC\MAIN\webapp\images\carousel-small"
TARGET_WIDTH = 800
TARGET_HEIGHT = 350

# Crear directorio de salida si no existe
os.makedirs(OUTPUT_PATH, exist_ok=True)

def resize_image_exact(input_path, output_path, width, height):
    """
    Redimensiona una imagen a tamaño exacto con relleno si es necesario
    """
    try:
        # Abrir imagen original
        with Image.open(input_path) as img:
            # Convertir a RGB si es necesario
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Crear imagen final con fondo blanco
            final_img = Image.new('RGB', (width, height), (255, 255, 255))
            
            # Calcular dimensiones manteniendo proporción
            img_ratio = img.width / img.height
            target_ratio = width / height
            
            if img_ratio > target_ratio:
                # Imagen más ancha - ajustar por ancho
                new_width = width
                new_height = int(width / img_ratio)
            else:
                # Imagen más alta - ajustar por altura
                new_height = height
                new_width = int(height * img_ratio)
            
            # Redimensionar imagen
            img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Centrar imagen redimensionada
            paste_x = (width - new_width) // 2
            paste_y = (height - new_height) // 2
            
            final_img.paste(img_resized, (paste_x, paste_y))
            
            # Guardar imagen optimizada
            final_img.save(output_path, 'JPEG', quality=90, optimize=True)
            
            print(f"✅ Procesada: {os.path.basename(input_path)} -> {os.path.basename(output_path)}")
            return True
            
    except Exception as e:
        print(f"❌ Error procesando {input_path}: {e}")
        return False

def main():
    print("🖼️  REDIMENSIONADOR COMPLETO DE IMÁGENES PARA CARRUSEL")
    print("=" * 60)
    print(f"Directorio origen: {IMAGES_PATH}")
    print(f"Directorio destino: {OUTPUT_PATH}")
    print(f"Tamaño objetivo: {TARGET_WIDTH}x{TARGET_HEIGHT}px")
    print("=" * 60)
    
    # Buscar todas las imágenes WhatsApp
    pattern = os.path.join(IMAGES_PATH, "WhatsApp Image*.jpeg")
    image_files = glob.glob(pattern)
    
    if not image_files:
        print("❌ No se encontraron imágenes WhatsApp en el directorio")
        return
    
    # Ordenar archivos para consistencia
    image_files.sort()
    
    print(f"📁 Encontradas {len(image_files)} imágenes para procesar")
    print()
    
    success_count = 0
    
    for i, image_path in enumerate(image_files, 1):
        # Crear nombre simplificado para el archivo de salida
        base_name = f"small_carousel_{i:02d}.jpg"
        output_path = os.path.join(OUTPUT_PATH, base_name)
        
        print(f"[{i:2d}/{len(image_files)}] Procesando: {os.path.basename(image_path)}")
        
        if resize_image_exact(image_path, output_path, TARGET_WIDTH, TARGET_HEIGHT):
            success_count += 1
    
    print()
    print("=" * 60)
    print(f"🎉 PROCESO COMPLETADO")
    print(f"✅ Imágenes procesadas exitosamente: {success_count}/{len(image_files)}")
    print(f"📂 Las imágenes están en: {OUTPUT_PATH}")
    print("=" * 60)
    
    # Mostrar lista de archivos generados
    if success_count > 0:
        print(f"\n📋 Archivos generados ({success_count} imágenes):")
        generated_files = []
        for file in sorted(os.listdir(OUTPUT_PATH)):
            if file.endswith('.jpg'):
                generated_files.append(file)
        
        # Mostrar en columnas
        for i in range(0, len(generated_files), 3):
            row = generated_files[i:i+3]
            print("   " + "  ".join(f"- {file:<22}" for file in row))
        
        print(f"\n🎯 Total de imágenes para el carrusel: {len(generated_files)}")

if __name__ == "__main__":
    main()
