import argparse
import pandas as pd
from data_loader import DataLoader
from kpi_monitor import KPIMonitor
from deviation_detector import DeviationDetector
from causal_analyzer import CausalAnalyzer
from action_recommender import ActionRecommender
from agent import LangChainAgent
import os
from dotenv import load_dotenv

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Retail KPI Monitoring System")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Monitor Command
    monitor_parser = subparsers.add_parser("monitor", help="Monitor KPI metrics")
    monitor_parser.add_argument("--days", type=int, default=30, help="Number of days to look back")
    monitor_parser.add_argument("--category", type=str, help="Filter by category")

    # Check Status (Latest deviations)
    status_parser = subparsers.add_parser("status", help="Check latest KPI status and deviations")
    
    # Analyze Command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze causes for a specific deviation")
    analyze_parser.add_argument("date", type=str, help="Date of deviation (YYYY-MM-DD)")
    analyze_parser.add_argument("type", type=str, choices=['Decline', 'Increase'], help="Type of deviation")

    # Recommend Command
    recommend_parser = subparsers.add_parser("recommend", help="Get action recommendations")
    recommend_parser.add_argument("date", type=str, help="Date of deviation (YYYY-MM-DD)")
    recommend_parser.add_argument("type", type=str, choices=['Decline', 'Increase'], help="Type of deviation")

    # Query Command
    query_parser = subparsers.add_parser("query", help="Ask questions in natural language")
    query_parser.add_argument("question", type=str, help="The question to ask")

    args = parser.parse_args()

    # Initialize components
    try:
        loader = DataLoader()
        data = loader.get_data()
    except FileNotFoundError:
        print("Error: kpi_data.csv not found. Please run 'python generate_data.py' first.")
        return

    monitor = KPIMonitor(data)
    detector = DeviationDetector(data)
    analyzer = CausalAnalyzer(data)
    recommender = ActionRecommender()
    
    if args.command == "monitor":
        print(f"--- Revenue Monitor (Last {args.days} Days) ---")
        if args.category:
            # This is a simplified filter, ideally KPIMonitor would handle this
            category_data = data[data['Category'] == args.category]
            monitor_cat = KPIMonitor(category_data)
            revenue = monitor_cat.get_daily_revenue().tail(args.days)
        else:
            revenue = monitor.get_daily_revenue().tail(args.days)
        print(revenue)

    elif args.command == "status":
        print("--- Latest KPI Status & Deviations ---")
        deviations = detector.detect_deviations()
        if not deviations.empty:
            latest_deviations = deviations.tail(5)
            print(latest_deviations)
            
            # Save alerts
            deviations.to_csv('alerts_log.csv', index=False)
            print("\nAlerts saved to alerts_log.csv")
        else:
            print("No significant deviations detected.")

    elif args.command == "analyze":
        print(f"--- Causal Analysis for {args.date} ({args.type}) ---")
        causes = analyzer.analyze_cause(args.date, args.type)
        if isinstance(causes, list):
            for i, cause in enumerate(causes, 1):
                print(f"{i}. {cause}")
        else:
            print(causes)

    elif args.command == "recommend":
        print(f"--- Action Recommendations for {args.date} ---")
        causes = analyzer.analyze_cause(args.date, args.type)
        recommendations = recommender.recommend_actions(causes)
        
        print("Subject: Revenue Deviation – Recommended Actions")
        for rec in recommendations:
            print(f"- {rec}")
            
        # Save recommendations
        with open('recommendations.csv', 'a') as f:
            f.write(f"{args.date},{args.type},\"{'; '.join(recommendations)}\"\n")
        print("\nRecommendations appended to recommendations.csv")

    elif args.command == "query":
        print(f"--- AI Agent Query: '{args.question}' ---")
        agent = LangChainAgent(data)
        response = agent.query(args.question)
        print(response)

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
