# F1-Tyre-Performance-Analyzer
A Python tool that analyzes Formula 1 tyre performance during races using real telemetry data from the FastF1 library.


What It Does

- **Analyzes tyre compounds** used by each driver in a race
- **Compares performance** between Soft, Medium, and Hard tyres
- **Calculates average lap times** for each compound
- **Identifies the fastest tyre** for the race weekend
- **Shows tyre degradation** across different stints

##  Features

- **Automatic data loading** from FastF1 API
- **Smart data filtering** (excludes pit stops and slow laps)
- **Clear visual output** with emojis and formatting
- **Error handling** for unavailable data
- **Cache system** for faster subsequent runs

##  Project Structure
f1-tyre-analysis/
├── tyre_analyzer.py # Main analysis script
├── README.md # This file
└── cache/ # Auto-created data cache
