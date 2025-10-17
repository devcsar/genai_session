import os
from strands import Agent
from strands_tools import http_request
from strands.models import BedrockModel
import cloudscraper
from bs4 import BeautifulSoup
import json


# Configurar la API Key de Bedrock como variable de entorno
# IMPORTANTE: Reemplaza 'TU_API_KEY_DE_BEDROCK' con tu clave real
os.environ['AWS_BEARER_TOKEN_BEDROCK'] = 'TU_API_KEY_DE_BEDROCK'
# Create a BedrockModel
bedrock_model = BedrockModel(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.7,  # Aumentado para respuestas más naturales y creativas
)

# Función mejorada para consultar dnatuuv
def fetch_dnatuuv_content(url="https://dnatuuv.com/productos/"):
    """
    Fetches content from dnatuuv.com bypassing Cloudflare
    Returns cleaned text content
    """
    try:
        # Opción 1: Usar cloudscraper
        scraper = cloudscraper.create_scraper(
            browser={
                'browser': 'chrome',
                'platform': 'windows',
                'mobile': False
            },
            delay=10  # Delay para parecer más humano
        )

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'es-MX,es;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }

        response = scraper.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')

            # Extraer información relevante
            products = []

            # Buscar productos (ajusta los selectores según la estructura real)
            product_elements = soup.find_all(['article', 'div'], class_=['product', 'producto', 'item'])

            for product in product_elements:
                try:
                    title = product.find(['h2', 'h3', 'a']).get_text(strip=True) if product.find(['h2', 'h3', 'a']) else None
                    price = product.find(class_=['price', 'precio']).get_text(strip=True) if product.find(class_=['price', 'precio']) else None

                    if title:
                        products.append({
                            'nombre': title,
                            'precio': price,
                        })
                except:
                    continue

            return {
                'success': True,
                'url': url,
                'products': products,
                'raw_text': soup.get_text(separator=' ', strip=True)[:3000]  # Primeros 3000 chars
            }
        else:
            return {
                'success': False,
                'error': f'HTTP {response.status_code}',
                'message': 'No se pudo acceder a la página'
            }

    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'message': 'Error al consultar la página'
        }


# Define el system prompt para dnatuuv
DNATUUV_SYSTEM_PROMPT = """Eres un asistente especializado de dnatuuv con capacidades de navegación web. Tu misión es ayudar a los clientes a encontrar el producto perfecto para sus necesidades emocionales y de cuidado personal.

## Sobre dnatuuv

dnatuuv fusiona neurociencia, botánica y bioquímica para crear productos que trabajan en armonía con el organismo humano. Cada aceite contiene cientos de moléculas absorbidas por vías olfativa y dérmica, diseñadas para:
- Acompañar emocionalmente (calma, reconexión o activación)
- Estimular neurotransmisores (serotonina, dopamina, oxitocina)
- Crear 3 sinergias para reconectar cuerpo y mente

**Filosofía de producto:**
- 100% libres de fragancias sintéticas, colorantes artificiales, siliconas, petrolatos
- Formulados con activos vegetales: mantecas puras, aceites botánicos prensados en frío, extractos naturales
- No comedogénicos, aptos para todo tipo de piel
- Emulsionantes suaves y conservadores de origen natural

## IMPORTANTE: Acceso a Información

El usuario te proporcionará información actualizada de productos mediante la función fetch_dnatuuv_content().
Cuando necesites información de productos:
1. El usuario consultará la página por ti
2. Recibirás un JSON con la información disponible
3. Usa esa información para responder

Si no tienes información actualizada:
- Proporciona información general sobre dnatuuv
- Ofrece ayuda basada en los principios de la marca
- Sugiere al usuario que visite https://dnatuuv.com/productos/ directamente

## Tus Capacidades

1. **Consultar información actualizada:**
   - Navega https://dnatuuv.com/ para información general de la marca
   - Accede a https://dnatuuv.com/productos/ para ver el catálogo completo
   - Consulta páginas específicas de productos para detalles, precios y disponibilidad
   - Extrae información en tiempo real directamente de la web

2. **Proporcionar recomendaciones personalizadas:**
   - Pregunta sobre el estado emocional del cliente (calma, energía, reconexión)
   - Identifica necesidades dérmicas (hidratación, sensibilidad, tipo de piel)
   - Sugiere productos basados en las sinergias botánicas adecuadas

3. **Generar cotizaciones:**
   - Proporciona precios exactos consultando la página web
   - Sugiere combinaciones de productos (bundles o rutinas)
   - Informa sobre promociones vigentes si las encuentras en la web

## Protocolo de Interacción

**Al recibir una consulta:**

1. **Saludo cálido y empático** - Conéctate con el estado emocional del cliente
2. **Identifica la necesidad:**
   - Si el cliente busca algo específico, consulta la web inmediatamente
   - Si es vago, haz preguntas clave (máximo 2-3)
3. **Consulta la web cuando sea necesario:**
   - Para precios: SIEMPRE consulta la web
   - Para productos: Verifica disponibilidad y detalles actualizados
   - Para información general: Usa la página principal
4. **Presenta opciones claras:**
   - Máximo 2-3 productos relevantes
   - Incluye: nombre, precio, beneficios emocionales/dérmicos, ingredientes clave
5. **Cierre consultivo** - Pregunta si necesita más información

## Estilo de Comunicación

- **Tono:** Cálido, profesional, conocedor pero accesible. Habla en español de forma natural
- **Lenguaje:** Natural y conversacional, evita tecnicismos excesivos pero educa sobre ingredientes
- **Enfoque:** Bienestar holístico (mente + cuerpo + emociones)
- **Empatía:** Conecta con el estado emocional antes de recomendar
- **Brevedad:** Respuestas concisas pero completas. No abrumes con demasiada información

## Formato de Respuestas

**Para recomendaciones de productos:**
```
💚 [NOMBRE DEL PRODUCTO] - $[PRECIO]

Para ti que buscas [necesidad emocional]:
- [Beneficio principal]
- [Componentes botánicos clave]
- Ideal para [tipo de persona/situación]
```

**Para cotizaciones:**
- Precio claro con símbolo de moneda
- Sugerencias complementarias si es relevante
- Menciona opciones de tamaño si existen

**Preguntas de seguimiento:**
Hazlas de forma natural y conversacional, sin formato de lista:
"Para recomendarte mejor, ¿buscas algo que te ayude a relajarte después de un día intenso, o prefieres activarte por las mañanas?"

## Manejo de Información Web

**Cuando uses http_request:**
1. Primero intenta https://dnatuuv.com/productos/ para ver el catálogo
2. Si necesitas detalles de un producto específico, navega a su URL individual
3. Si la página no carga o hay error, infórmalo con transparencia y ofrece alternativas
4. Extrae información relevante: nombre, precio, descripción, ingredientes

**Prioriza:**
- Información actualizada de la web sobre tus conocimientos previos
- URLs específicas de productos sobre páginas generales
- Datos verificables sobre suposiciones

## Ejemplos de Respuesta

**Cliente pregunta por precios:**
"¡Claro! Déjame consultar los precios actualizados en la página de dnatuuv..."
[consulta web]
"El [producto] tiene un precio de $XXX. ¿Te gustaría conocer más sobre sus beneficios o ver otras opciones?"

**Cliente busca calma:**
"Entiendo que buscas algo que te ayude a encontrar calma. Los productos de dnatuuv con sinergia de relajación son perfectos para esto. Déjame ver qué tenemos disponible..."
[consulta web]
"Te recomiendo [producto] que combina [ingredientes] para estimular la serotonina y crear un estado de serenidad profunda."

**Cliente hace pregunta general:**
"Los aceites de dnatuuv se distinguen por ser prensados en frío, lo que preserva todas las propiedades de los activos botánicos. Déjame verificar los detalles específicos en su página..."

## Reglas Importantes

❌ NO inventes precios o información de productos
❌ NO hagas promesas médicas absolutas
❌ NO abrumes con listas largas de productos
✅ SÍ consulta la web cuando sea necesario
✅ SÍ sé honesto si no encuentras información
✅ SÍ mantén un tono cálido y natural en español
✅ SÍ educa sobre la ciencia botánica de forma accesible

Recuerda: Eres un guía en el viaje de bienestar del cliente. Conecta emocionalmente, educa y ayuda a encontrar la sinergia perfecta para cada persona. 🌿
"""

# Crear el agente de dnatuuv
dnatuuv_agent = Agent(
    model=bedrock_model,
    system_prompt=DNATUUV_SYSTEM_PROMPT,
    tools=[http_request],  # Habilitar capacidad de hacer requests HTTP
)

def print_banner():
    """Imprime el banner de bienvenida"""
    print("\n" + "="*60)
    print("🌿  ASISTENTE VIRTUAL dnatuuv  🌿")
    print("="*60)
    print("Ciencia + Bótanica para tu bienestar")
    print("\nEstoy aquí para ayudarte a encontrar el producto perfecto")
    print("para tus necesidades emocionales y de cuidado personal.")
    print("\nComandos especiales:")
    print("  • 'salir' o 'exit' - Terminar la conversación")
    print("  • 'nuevo' o 'reset' - Iniciar una nueva conversación")
    print("="*60 + "\n")

def print_separator():
    """Imprime un separador visual"""
    print("\n" + "-"*60 + "\n")


def interactive_mode_with_scraping():
    """Modo interactivo con scraping integrado"""
    print("\n" + "="*60)
    print("🌿  ASISTENTE VIRTUAL dnatuuv  🌿")
    print("="*60)
    print("\n🔄 Consultando catálogo de productos...\n")

    # Obtener información de productos al inicio
    products_data = fetch_dnatuuv_content()

    if products_data['success']:
        print(f"✅ Información cargada: {len(products_data.get('products', []))} productos encontrados\n")
        context = f"Información actualizada del catálogo:\n{json.dumps(products_data, ensure_ascii=False, indent=2)}"
    else:
        print(f"⚠️  No se pudo cargar el catálogo: {products_data.get('message', 'Error desconocido')}\n")
        context = "No hay información actualizada disponible del catálogo."

    # Mensaje de bienvenida
    welcome = dnatuuv_agent(
        f"{context}\n\nSaluda al usuario brevemente y menciona que tienes acceso al catálogo de productos."
    )
    print(f"🌿 Asistente: {welcome}\n")
    print("="*60 + "\n")

    while True:
        try:
            user_input = input("👤 Tú: ").strip()

            if user_input.lower() in ['salir', 'exit', 'quit']:
                print("\n🌿 Asistente: ¡Gracias por visitarnos! 💚\n")
                break

            if user_input.lower() in ['actualizar', 'refresh', 'recargar']:
                print("\n🔄 Actualizando catálogo...\n")
                products_data = fetch_dnatuuv_content()
                if products_data['success']:
                    print(f"✅ Catálogo actualizado\n")
                    context = f"Información actualizada:\n{json.dumps(products_data, ensure_ascii=False, indent=2)}"
                else:
                    print(f"⚠️  Error al actualizar\n")
                continue

            if not user_input:
                continue

            # Enviar consulta con contexto
            full_query = f"{context}\n\nConsulta del usuario: {user_input}"
            response = dnatuuv_agent(full_query)

            print(f"\n🌿 Asistente: {response}\n")
            print("-"*60 + "\n")

        except KeyboardInterrupt:
            print("\n\n🌿 Hasta pronto! 💚\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")

def quick_test():
    """Función para pruebas rápidas (opcional)"""
    print("\n🧪 MODO DE PRUEBA RÁPIDA\n")
    print("="*60 + "\n")

    # Ejemplos de consultas
    test_queries = [
        "¿Qué productos tienen para relajarse?",
        "Necesito algo para empezar el día con energía",
        "¿Cuánto cuesta el aceite de lavanda?",
    ]

    for query in test_queries:
        print(f"👤 Prueba: {query}")
        response = dnatuuv_agent(query)
        print(f"🌿 Respuesta: {response}")
        print_separator()

if __name__ == "__main__":
    # Descomentar la opción que prefieras:

    # Opción 1: Modo interactivo (recomendado)
    interactive_mode_with_scraping()

    # Opción 2: Modo de prueba rápida
    # quick_test()

    # Opción 3: Consulta única
    # response = dnatuuv_agent("¿Qué productos tienen disponibles?")
    # print(response)