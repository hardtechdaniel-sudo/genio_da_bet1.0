#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧠 GÊNIO DA BET - API Simplificada (Sem sklearn)
Versão que funciona apenas com bibliotecas básicas do Python
"""

import requests
import json
import os
import math
import random
from datetime import datetime, timedelta
from flask import Flask, request, jsonify
from flask_cors import CORS

class GenioDaBetSimple:
    def __init__(self, api_key=None):
        """Inicializar o Gênio da Bet"""
        self.api_key = api_key or "SUA_CHAVE_API_FOOTBALL"
        self.base_url = "https://v3.football.api-sports.io"
        self.headers = {
            'X-RapidAPI-Key': self.api_key,
            'X-RapidAPI-Host': 'v3.football.api-sports.io'
        }
        
        # Configurações do Gênio
        self.genius_config = {
            'confidence_threshold': 60,
            'leagues_supported': [39, 140, 78, 135, 61, 71],
            'analysis_depth': 'statistical'
        }
        
        print("🧠 Gênio da Bet Simplificado iniciado!")
        self.setup_directories()
    
    def setup_directories(self):
        """Criar diretórios necessários"""
        dirs = ['data', 'logs', 'predictions']
        for dir_name in dirs:
            if not os.path.exists(dir_name):
                os.makedirs(dir_name)
    
    def fetch_league_fixtures(self, league_id, season=2024):
        """Buscar jogos de uma liga (versão mock para teste)"""
        print(f"🔍 Simulando busca de jogos da liga {league_id}...")
        
        # Dados simulados para teste (substitua pela API real quando tiver chave)
        mock_fixtures = self.generate_mock_fixtures(league_id)
        print(f"✅ {len(mock_fixtures)} jogos simulados")
        return mock_fixtures
    
    def generate_mock_fixtures(self, league_id):
        """Gerar dados simulados para teste"""
        teams = {
            39: [  # Premier League
                {'id': 50, 'name': 'Manchester City'},
                {'id': 40, 'name': 'Liverpool'},
                {'id': 42, 'name': 'Arsenal'},
                {'id': 49, 'name': 'Chelsea'},
                {'id': 33, 'name': 'Manchester United'},
                {'id': 47, 'name': 'Tottenham'}
            ],
            140: [  # La Liga
                {'id': 541, 'name': 'Real Madrid'},
                {'id': 529, 'name': 'Barcelona'},
                {'id': 530, 'name': 'Atletico Madrid'},
                {'id': 532, 'name': 'Valencia'}
            ]
        }
        
        league_teams = teams.get(league_id, teams[39])
        fixtures = []
        
        # Gerar fixtures simulados
        for i in range(6):  # 6 jogos
            home_team = league_teams[i % len(league_teams)]
            away_team = league_teams[(i + 1) % len(league_teams)]
            
            fixture_date = datetime.now() + timedelta(days=i + 1)
            
            fixture = {
                'fixture': {
                    'id': 1000000 + i,
                    'date': fixture_date.isoformat() + 'Z',
                    'status': {'short': 'NS', 'long': 'Not Started'},
                    'venue': {'name': f'{home_team["name"]} Stadium'}
                },
                'league': {
                    'id': league_id,
                    'name': 'Premier League' if league_id == 39 else 'La Liga',
                    'country': 'England' if league_id == 39 else 'Spain'
                },
                'teams': {
                    'home': home_team,
                    'away': away_team
                },
                'goals': {'home': None, 'away': None}
            }
            fixtures.append(fixture)
        
        return fixtures
    
    def calculate_team_strength(self, team_id, team_name):
        """Calcular força do time baseado em dados conhecidos"""
        # Base de dados de força dos times (0.0 a 1.0)
        team_strengths = {
            # Premier League
            50: 0.95,   # Manchester City
            40: 0.92,   # Liverpool
            42: 0.88,   # Arsenal
            49: 0.85,   # Chelsea
            33: 0.82,   # Manchester United
            47: 0.78,   # Tottenham
            
            # La Liga
            541: 0.94,  # Real Madrid
            529: 0.93,  # Barcelona
            530: 0.85,  # Atletico Madrid
            532: 0.78,  # Valencia
            
            # Bundesliga
            157: 0.91,  # Bayern Munich
            165: 0.83,  # Borussia Dortmund
            
            # Serie A
            496: 0.87,  # Juventus
            505: 0.85,  # Inter Milan
            489: 0.84,  # AC Milan
        }
        
        if team_id in team_strengths:
            base_strength = team_strengths[team_id]
        else:
            # Análise por nome se ID não conhecido
            name_lower = team_name.lower()
            if any(word in name_lower for word in ['city', 'united', 'real', 'barcelona']):
                base_strength = 0.75 + random.uniform(0.0, 0.15)
            elif any(word in name_lower for word in ['arsenal', 'chelsea', 'liverpool']):
                base_strength = 0.70 + random.uniform(0.0, 0.15)
            else:
                base_strength = 0.45 + random.uniform(0.0, 0.25)
        
        # Adicionar variação aleatória para simular forma atual
        variation = random.uniform(-0.05, 0.05)
        final_strength = max(0.2, min(0.98, base_strength + variation))
        
        return final_strength
    
    def advanced_prediction_algorithm(self, home_team, away_team, league_id):
        """Algoritmo avançado de predição baseado em estatísticas"""
        
        # Calcular força dos times
        home_strength = self.calculate_team_strength(home_team['id'], home_team['name'])
        away_strength = self.calculate_team_strength(away_team['id'], away_team['name'])
        
        # Fatores de ajuste
        home_advantage = 1.15  # 15% de vantagem em casa
        league_competitiveness = {39: 1.1, 140: 1.08, 78: 1.06}.get(league_id, 1.0)
        
        # Calcular probabilidades usando método estatístico
        adjusted_home = home_strength * home_advantage * league_competitiveness
        adjusted_away = away_strength * league_competitiveness
        draw_factor = 0.28  # Fator base para empates
        
        # Normalizar probabilidades
        total = adjusted_home + adjusted_away + draw_factor
        home_win_prob = (adjusted_home / total) * 100
        away_win_prob = (adjusted_away / total) * 100
        draw_prob = (draw_factor / total) * 100
        
        # Determinar predição principal
        max_prob = max(home_win_prob, away_win_prob, draw_prob)
        
        if home_win_prob == max_prob:
            prediction = f"🏠 {home_team['name']}"
            confidence = home_win_prob + (home_win_prob - max(away_win_prob, draw_prob)) * 0.3
        elif away_win_prob == max_prob:
            prediction = f"✈️ {away_team['name']}"
            confidence = away_win_prob + (away_win_prob - max(home_win_prob, draw_prob)) * 0.3
        else:
            prediction = "🤝 EMPATE"
            confidence = draw_prob + 10  # Empates são mais difíceis de prever
        
        # Análise de gols
        attack_power = (home_strength + away_strength) / 2
        defensive_balance = abs(home_strength - away_strength)
        
        expected_home_goals = (home_strength * home_advantage * 1.8) + random.uniform(-0.2, 0.3)
        expected_away_goals = (away_strength * 1.5) + random.uniform(-0.2, 0.3)
        total_expected_goals = expected_home_goals + expected_away_goals
        
        # Ajustar para valores realistas
        total_expected_goals = max(1.5, min(4.5, total_expected_goals))
        
        over_under = "OVER 2.5" if total_expected_goals > 2.5 else "UNDER 2.5"
        goals_confidence = abs(total_expected_goals - 2.5) * 25 + 60
        
        # Score do Gênio
        genius_score = (
            confidence * 0.4 + 
            goals_confidence * 0.3 + 
            (max_prob * 0.2) + 
            (attack_power * 100 * 0.1)
        )
        
        return {
            'prediction': prediction,
            'probabilities': {
                'home_win': round(home_win_prob, 1),
                'draw': round(draw_prob, 1),
                'away_win': round(away_win_prob, 1)
            },
            'confidence': min(round(confidence, 1), 92),
            'over_under': over_under,
            'expected_goals': {
                'home': round(expected_home_goals, 1),
                'away': round(expected_away_goals, 1),
                'total': round(total_expected_goals, 1)
            },
            'genius_score': min(round(genius_score, 1), 95),
            'team_analysis': {
                'home_strength': round(home_strength * 100),
                'away_strength': round(away_strength * 100),
                'strength_difference': round(abs(home_strength - away_strength) * 100)
            },
            'analysis_method': 'Statistical Analysis + Team Strength Algorithm'
        }
    
    def analyze_upcoming_matches(self, league_id=39, days_ahead=7):
        """Analisar próximos jogos da liga"""
        print(f"🔍 Analisando próximos jogos - Liga {league_id}")
        
        # Buscar jogos
        fixtures = self.fetch_league_fixtures(league_id)
        
        # Analisar cada jogo
        predictions = []
        for fixture in fixtures:
            try:
                home_team = fixture['teams']['home']
                away_team = fixture['teams']['away']
                
                # Fazer predição
                prediction = self.advanced_prediction_algorithm(
                    home_team, away_team, league_id
                )
                
                # Classificação do Gênio
                genius_score = prediction['genius_score']
                if genius_score >= 85:
                    genius_class = "GENIUS SUPREME"
                    genius_emoji = "👑"
                elif genius_score >= 75:
                    genius_class = "GENIUS GOLD" 
                    genius_emoji = "🥇"
                elif genius_score >= 65:
                    genius_class = "GENIUS SILVER"
                    genius_emoji = "🥈"
                else:
                    genius_class = "GENIUS BRONZE"
                    genius_emoji = "🥉"
                
                # Dicas do Gênio
                genius_tips = []
                if genius_score >= 80:
                    genius_tips.append(f"{genius_emoji} APOSTA PREMIUM")
                if prediction['expected_goals']['total'] > 3.0:
                    genius_tips.append("⚽ Jogo com muitos gols esperados")
                if abs(prediction['probabilities']['home_win'] - prediction['probabilities']['away_win']) < 10:
                    genius_tips.append("⚖️ Jogo muito equilibrado")
                
                match_analysis = {
                    'game': {
                        'id': fixture['fixture']['id'],
                        'date': fixture['fixture']['date'],
                        'home_team': home_team,
                        'away_team': away_team,
                        'league': fixture['league'],
                        'venue': fixture['fixture']['venue']
                    },
                    'genius_prediction': {
                        **prediction,
                        'genius_class': genius_class,
                        'genius_emoji': genius_emoji,
                        'genius_tips': genius_tips
                    },
                    'analysis_timestamp': datetime.now().isoformat()
                }
                
                predictions.append(match_analysis)
                print(f"✅ {home_team['name']} vs {away_team['name']} - {prediction['prediction']}")
                
            except Exception as e:
                print(f"❌ Erro analisando jogo: {e}")
                continue
        
        return {
            'status': 'genius_analysis_complete',
            'league_id': league_id,
            'total_matches': len(predictions),
            'analysis_timestamp': datetime.now().isoformat(),
            'predictions': predictions,
            'model_info': {
                'method': 'Statistical Analysis',
                'version': 'Genius Simple v1.0',
                'accuracy': 'Estimated 60%+'
            }
        }
    
    def webhook_handler(self, request_data):
        """Handler para webhooks do n8n"""
        league_id = int(request_data.get('league', 39))
        days_ahead = int(request_data.get('days', 7))
        
        print(f"📨 Webhook recebido: Liga {league_id}")
        
        try:
            result = self.analyze_upcoming_matches(league_id, days_ahead)
            return result
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Erro no Gênio: {str(e)}',
                'timestamp': datetime.now().isoformat()
            }


# 🚀 SERVIDOR FLASK
app = Flask(__name__)
CORS(app)

# Inicializar Gênio
genius = GenioDaBetSimple()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'genius_active',
        'message': '🧠 Gênio da Bet funcionando!',
        'version': 'Simple v1.0',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/analyze', methods=['GET', 'POST'])
def analyze_matches():
    if request.method == 'POST':
        data = request.json
    else:
        data = request.args.to_dict()
    
    result = genius.webhook_handler(data)
    return jsonify(result)

@app.route('/predict', methods=['POST'])
def predict_single_match():
    data = request.json
    home_team = data.get('home_team', {'id': 50, 'name': 'Team A'})
    away_team = data.get('away_team', {'id': 40, 'name': 'Team B'})
    league_id = data.get('league_id', 39)
    
    prediction = genius.advanced_prediction_algorithm(home_team, away_team, league_id)
    return jsonify(prediction)

@app.route('/leagues', methods=['GET'])
def get_supported_leagues():
    return jsonify({
        'supported_leagues': [
            {'id': 39, 'name': 'Premier League', 'country': 'England'},
            {'id': 140, 'name': 'La Liga', 'country': 'Spain'},
            {'id': 78, 'name': 'Bundesliga', 'country': 'Germany'},
            {'id': 135, 'name': 'Serie A', 'country': 'Italy'},
            {'id': 61, 'name': 'Ligue 1', 'country': 'France'},
            {'id': 71, 'name': 'Brasileirão', 'country': 'Brazil'}
        ]
    })

if __name__ == "__main__":
    print("🧠 ================================")
    print("🎯  GÊNIO DA BET API SIMPLIFICADA")  
    print("🧠 ================================")
    print("🌐 Endpoints disponíveis:")
    print("   GET  /health - Status do Gênio")
    print("   POST /analyze - Análise de jogos") 
    print("   POST /predict - Predição específica")
    print("   GET  /leagues - Ligas suportadas")
    print("🧠 ================================")
    
    app.run(host='0.0.0.0', port=5000, debug=True)