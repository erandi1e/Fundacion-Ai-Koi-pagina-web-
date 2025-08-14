"""
Script para crear imágenes distintivas para el carrusel
Agrega marcos de colores y números para diferenciar claramente cada imagen
"""

from PIL import Image, ImageDraw, ImageFont
import os
import glob

# Configuración
IMAGES_PATH = r"C:\Users\DELL\OneDrive\Escritorio\PROYECTO KAI JAVA\SRC\MAIN\webapp\images"
OUTPUT_PATH = r"C:\Users\DELL\OneDrive\Escritorio\PROYECTO KAI JAVA\SRC\MAIN\webapp\images\carousel-small"
TARGET_WIDTH = 800
TARGET_HEIGHT = 350

# Colores distintivos para cada imagen
COLORS = [
    (255, 107, 107),  # Rojo claro
    (54, 162, 235),   # Azul
    (255, 206, 84),   # Amarillo
    (75, 192, 192),   # Verde agua
    (153, 102, 255),  # Púrpura
    (255, 159, 64),   # Naranja
    (199, 199, 199),  # Gris
    (83, 102, 255),   # Azul índigo
    (255, 99, 132),   # Rosa
    (54, 235, 162),   # Verde claro
    (235, 54, 162),   # Magenta
    (162, 235, 54),   # Lima
    (235, 162, 54),   # Dorado
    (162, 54, 235),   # Violeta
]

# Crear directorio de salida si no existe
os.makedirs(OUTPUT_PATH, exist_ok=True)

def create_distinctive_image(input_path, output_path, width, height, color, number):
    """
    Crea una imagen distintiva con marco de color y número
    """
    try:
        # Abrir imagen original
        with Image.open(input_path) as img:
            # Convertir a RGB si es necesario
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Crear imagen final con fondo del color distintivo
            final_img = Image.new('RGB', (width, height), color)
            
            # Calcular dimensiones para la imagen interna (con margen para el marco)
            inner_width = width - 20
            inner_height = height - 20
            
            # Calcular dimensiones manteniendo proporción
            img_ratio = img.width / img.height
            target_ratio = inner_width / inner_height
            
            if img_ratio > target_ratio:
                # Imagen más ancha - ajustar por ancho
                new_width = inner_width
                new_height = int(inner_width / img_ratio)
            else:
                # Imagen más alta - ajustar por altura
                new_height = inner_height
                new_width = int(inner_height * img_ratio)
            
            # Redimensionar imagen
            img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Centrar imagen redimensionada con margen
            paste_x = (width - new_width) // 2
            paste_y = (height - new_height) // 2
            
            final_img.paste(img_resized, (paste_x, paste_y))
            
            # Agregar número grande en la esquina
            draw = ImageDraw.Draw(final_img)
            
            # Intentar cargar una fuente grande
            try:
                font = ImageFont.truetype("arial.ttf", 60)
            except:
                try:
                    font = ImageFont.truetype("Arial.ttf", 60)
                except:
                    font = ImageFont.load_default()
            
            # Dibujar número en círculo blanco
            circle_size = 80
            circle_x = width - circle_size - 10
            circle_y = 10
            
            # Círculo blanco de fondo
            draw.ellipse([circle_x, circle_y, circle_x + circle_size, circle_y + circle_size], 
                        fill=(255, 255, 255), outline=(0, 0, 0), width=3)
            
            # Número negro centrado
            text = str(number)
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            text_x = circle_x + (circle_size - text_width) // 2
            text_y = circle_y + (circle_size - text_height) // 2
            
            draw.text((text_x, text_y), text, fill=(0, 0, 0), font=font)
            
            # Guardar imagen optimizada
            final_img.save(output_path, 'JPEG', quality=95, optimize=True)
            
            print(f"✅ Creada imagen distintiva {number}: {os.path.basename(output_path)}")
            return True
            
    except Exception as e:
        print(f"❌ Error procesando {input_path}: {e}")
        return False

def main():
    print("🎨 CREADOR DE IMÁGENES DISTINTIVAS PARA CARRUSEL")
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
    
    # Tomar solo las primeras 14 imágenes
    image_files = image_files[:14]
    
    print(f"📁 Procesando {len(image_files)} imágenes distintivas")
    print()
    
    success_count = 0
    
    for i, image_path in enumerate(image_files, 1):
        # Crear nombre para el archivo de salida
        base_name = f"small_carousel_{i:02d}.jpg"
        output_path = os.path.join(OUTPUT_PATH, base_name)
        
        # Seleccionar color distintivo
        color = COLORS[(i - 1) % len(COLORS)]
        
        print(f"[{i:2d}/{len(image_files)}] Procesando con color {color}: {os.path.basename(image_path)}")
        
        if create_distinctive_image(image_path, output_path, TARGET_WIDTH, TARGET_HEIGHT, color, i):
            success_count += 1
    
    print()
    print("=" * 60)
    print(f"🎉 PROCESO COMPLETADO")
    print(f"✅ Imágenes distintivas creadas: {success_count}/{len(image_files)}")
    print(f"📂 Las imágenes están en: {OUTPUT_PATH}")
    print("=" * 60)
    
    print(f"\n🎯 Cada imagen ahora tiene:")
    print("   - Marco de color distintivo")
    print("   - Número visible en círculo blanco")
    print("   - Tamaño uniforme de 800x350px")
    print("\n¡Ahora será IMPOSIBLE no ver la diferencia entre imágenes!")

if __name__ == "__main__":
    main()
