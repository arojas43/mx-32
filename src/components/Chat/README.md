# Componente de Chatbot

Esta carpeta contiene la implementación del chatbot de la aplicación.

## Funcionamiento

El chatbot está construido con React y se comunica con un endpoint de la API para obtener respuestas. La interfaz de usuario del chat se encuentra en `index.tsx`.

-   **`src/components/Chat/index.tsx`**: Contiene el componente de React que renderiza la interfaz del chat, maneja el estado de los mensajes y envía las preguntas del usuario al backend.
-   **`src/pages/api/chat.ts`**: Es el endpoint de la API que recibe los mensajes del usuario. Este endpoint procesa la pregunta y devuelve una respuesta, que luego se muestra en la interfaz del chat.

## API

El componente de chat realiza una petición `POST` al endpoint `/api/chat` con el siguiente formato:

```json
{
  "prompt": "El mensaje del usuario"
}
```

El endpoint responde con un objeto que contiene la respuesta del chatbot.
