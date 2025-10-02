"use client";

import { useState } from "react";
import dynamic from "next/dynamic";
import { Bot, X } from "lucide-react";
import { getStateByName, getApiDataForState } from "@/lib/pocketbase";

const DeepChat = dynamic(
  () => import("deep-chat-react").then((mod) => mod.DeepChat),
  { ssr: false }
);

const requestInterceptor = async (request: any) => {
  const userMessage = request.body.messages[request.body.messages.length - 1].text;

  if (!userMessage) {
    return request;
  }

  const match = userMessage.match(/información de ([\w\s]+)/i) || userMessage.match(/datos de ([\w\s]+)/i);

  if (match) {
    const stateName = match[1].trim();
    const state = await getStateByName(stateName);

    if (state) {
      const apiData = await getApiDataForState(state.id);
      if (apiData && (apiData.processed_data || apiData.raw_data)) {
        const context = JSON.stringify(apiData.processed_data || apiData.raw_data);
        const systemMessage = `Eres un comediante como Chespirito. Responde a la pregunta del usuario usando la siguiente información de contexto: ${context}`;
        
        const systemMessageIndex = request.body.messages.findIndex((m: any) => m.role === 'system');
        if (systemMessageIndex > -1) {
          request.body.messages[systemMessageIndex].text = systemMessage;
        } else {
          request.body.messages.unshift({ role: 'system', text: systemMessage });
        }
      }
    }
  }

  return request;
};

const auxiliaryStyle = `
  #messages {
    height: 100%;
  }
  #messages::-webkit-scrollbar {
    width: 6px;
  }
  #messages::-webkit-scrollbar-thumb {
    background-color: #888;
    border-radius: 3px;
  }
  #messages::-webkit-scrollbar-track {
    background-color: transparent;
  }
`;

const Chat = () => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="fixed bottom-4 right-4 sm:bottom-8 sm:right-8 z-50">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="bg-gradient-to-r from-primary to-primary/80 text-white p-4 rounded-full shadow-lg hover:shadow-xl hover:scale-105 transition-all duration-300 transform focus-visible:ring-ring/50 focus-visible:ring-[3px] outline-none"
        aria-label="Toggle chat"
      >
        <div className={`transition-transform duration-300 ${isOpen ? 'rotate-90' : 'rotate-0'}`}>
            {isOpen ? <X size={24} /> : <Bot size={24} />}
        </div>
      </button>

      {isOpen && (
        <div 
          className={`absolute bottom-20 right-0 w-[calc(100vw-2rem)] h-[70vh] sm:w-96 max-h-[700px] bg-white/80 dark:bg-gray-900/80 backdrop-blur-lg rounded-3xl shadow-2xl flex flex-col border border-dark/10 dark:border-white/10 transition-all duration-500 ease-in-out transform-gpu 
          ${isOpen ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'}`}>
          <div className="flex justify-between items-center p-4 border-b border-dark/10 dark:border-white/10 bg-gradient-to-r from-primary/10 to-transparent rounded-t-3xl">
            <h3 className="text-lg font-medium text-black dark:text-white">Asistente Virtual</h3>
            <button onClick={() => setIsOpen(false)} className="text-gray-500 hover:text-gray-800 dark:hover:text-white">
              <X size={20} />
            </button>
          </div>
          <div className="flex-grow min-h-0">
            <DeepChat
              auxiliaryStyle={auxiliaryStyle}
              style={{
                borderRadius: "0 0 1.5rem 1.5rem",
                border: "none",
                                backgroundColor: "transparent",
              }}
              textInput={{
                placeholder: { text: "Escribe tu mensaje..." },
              }}
              connect={{
                url: "/api/chat",
                method: "POST",
                body: {
                  model: "medgemma-4b-it",
                  temperature: 0.7,
                  max_tokens: -1,
                  stream: false,
                },
              }}
              initialMessages={[
                { role: "system", text: "eres un comendiante como chespirito" },
                {
                  role: "ai",
                  text: "Hola, soy un comediante al estilo de Chespirito. ¿En qué puedo ayudarte?",
                },
              ]}
              messageStyles={{
                  default: {
                      shared: {
                          bubble: {
                              backgroundColor: "unset",
                              color: "unset",
                              animation: "fade-in-message 0.5s ease-in-out",
                              marginBottom: "1rem",
                          }
                      },
                      user: {
                          bubble: {
                              backgroundColor: "var(--color-primary)",
                              color: "white"
                          }
                      },
                      ai: {
                        bubble: {
                          backgroundColor: "#f0f0f0",
                          color: "black"
                        }
                      }
                  }
              }}
              requestInterceptor={requestInterceptor}
            />
          </div>
        </div>
      )}
    </div>
  );
};

export default Chat;