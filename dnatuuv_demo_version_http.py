import os
from strands import Agent
from strands_tools import http_request
from strands.models import BedrockModel


# Configurar la API Key de Bedrock como variable de entorno
# IMPORTANTE: Reemplaza 'TU_API_KEY_DE_BEDROCK' con tu clave real
os.environ['AWS_BEARER_TOKEN_BEDROCK'] = 'TU_API_KEY_DE_BEDROCK'
# Create a BedrockModel
bedrock_model = BedrockModel(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    temperature=0.7,  # Aumentado para respuestas más naturales y creativas
)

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

def interactive_mode():
    """Modo interactivo en consola"""
    print_banner()

    # Mensaje de bienvenida del agente
    welcome_message = dnatuuv_agent(
        "Saluda al usuario de forma cálida y breve. Preséntate y pregunta cómo puedes ayudarle hoy. Mantén tu saludo en máximo 3 líneas."
    )
    print(f"🌿 Asistente: {welcome_message}\n")

    conversation_history = []

    while True:
        try:
            # Obtener input del usuario
            user_input = input("👤 Tú: ").strip()

            # Verificar comandos especiales
            if user_input.lower() in ['salir', 'exit', 'quit']:
                print("\n🌿 Asistente: ¡Gracias por visitarnos! Que tengas un día lleno de bienestar. 💚\n")
                break

            if user_input.lower() in ['nuevo', 'reset', 'reiniciar']:
                print("\n✨ Iniciando nueva conversación...\n")
                conversation_history = []
                welcome_message = dnatuuv_agent(
                    "Saluda nuevamente al usuario de forma breve y pregunta cómo puedes ayudarle."
                )
                print(f"🌿 Asistente: {welcome_message}\n")
                continue

            if not user_input:
                print("Por favor, escribe tu pregunta o consulta.\n")
                continue

            # Enviar la consulta al agente
            print("\n🔍 Consultando...\n")
            response = dnatuuv_agent(user_input)

            # Mostrar respuesta
            print(f"🌿 Asistente: {response}")
            print_separator()

            # Guardar en historial (opcional, para referencia)
            conversation_history.append({
                "user": user_input,
                "assistant": response
            })

        except KeyboardInterrupt:
            print("\n\n🌿 Asistente: ¡Hasta pronto! 💚\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Por favor, intenta de nuevo.\n")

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
    interactive_mode()

    # Opción 2: Modo de prueba rápida
    # quick_test()

    # Opción 3: Consulta única
    # response = dnatuuv_agent("¿Qué productos tienen disponibles?")
    # print(response)