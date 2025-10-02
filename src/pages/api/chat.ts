import type { NextApiRequest, NextApiResponse } from 'next';

const LLM_URL = 'http://192.168.1.23:1234/v1/chat/completions';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', ['POST']);
    return res.status(405).end(`Method ${req.method} Not Allowed`);
  }

  try {
    const frontendBody = req.body;

    // ** THE FIX IS HERE **
    // Transform the messages array from {text: ...} to {content: ...}
    const transformedMessages = frontendBody.messages.map((message: any) => ({
      role: message.role,
      content: message.text,
    }));

    const completeBody = {
      model: "medgemma-4b-it",
      temperature: 0.7,
      max_tokens: -1,
      stream: false,
      messages: transformedMessages, // Use the new, transformed messages
    };

    const llmResponse = await fetch(LLM_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(completeBody),
    });

    const data = await llmResponse.json();

    if (!llmResponse.ok) {
      return res.status(llmResponse.status).json(data);
    }

    const answer = data.choices[0]?.message?.content;

    res.status(200).json({ text: answer });

  } catch (error) {
    console.error('Error in chat API route:', error);
    res.status(500).json({ error: 'Internal Server Error' });
  }
}
