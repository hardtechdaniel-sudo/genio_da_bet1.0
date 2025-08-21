const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname)));

console.log('🧠 Iniciando Gênio da Bet Server...');

// Página principal
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// API para receber dados do n8n
app.post('/webhook/results', (req, res) => {
    console.log('🧠 Gênio recebeu dados:', req.body);
    
    // Salvar dados com timestamp
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const filename = path.join(__dirname, '..', 'data', `genio_analysis_${timestamp}.json`);
    
    // Criar pasta data se não existir
    const dataDir = path.join(__dirname, '..', 'data');
    if (!fs.existsSync(dataDir)) {
        fs.mkdirSync(dataDir, { recursive: true });
    }
    
    fs.writeFileSync(filename, JSON.stringify(req.body, null, 2));
    
    res.json({ 
        status: 'genius_success', 
        message: 'Dados processados pelo Gênio!',
        filename: filename 
    });
});

// Health check
app.get('/health', (req, res) => {
    res.json({ 
        status: 'genius_active', 
        timestamp: new Date().toISOString(),
        service: 'genio-da-bet',
        message: '🧠 Gênio funcionando perfeitamente!'
    });
});

app.listen(PORT, () => {
    console.log('🧠 ===============================');
    console.log('🎯  GÊNIO DA BET ATIVO!');
    console.log('🧠 ===============================');
    console.log(`🌐 Acesse: http://localhost:${PORT}`);
    console.log(`💡 Sistema inteligente pronto!`);
    console.log('🧠 ===============================');
});