// server.js
import express from 'express';
import cors from 'cors';
import bodyParser from 'body-parser';
import OpenAI from 'openai';
import dotenv from 'dotenv';

dotenv.config();

const app = express();
app.use(cors());
app.use(bodyParser.json());

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

// Endpoint para recibir preguntas
app.post('/preguntar', async (req, res) => {
    try {
        const { pregunta } = req.body;

        const completion = await openai.chat.completions.create({
            model: "gpt-4",
            messages: [
                { role: "system", content: "Eres un tutor educativo experto. Responde de forma clara, concisa y didáctica, dando ejemplos y enlaces educativos si es posible." },
                { role: "user", content: pregunta }
            ],
            temperature: 0.7,
            max_tokens: 500
        });

        const respuesta = completion.choices[0].message.content;
        res.json({ respuesta });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: "Error en el servidor" });
    }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Servidor corriendo en puerto ${PORT}`));
