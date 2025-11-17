
import fastf1 as ff1
import pandas as pd


ff1.Cache.enable_cache('cache')

#load season
seasson = ff1.get_session(2025,21,'R')
seasson.load()


laps = seasson.laps

print(f" Loaded: {seasson.event['EventName']} Race")
print(f" Total laps in race: {seasson.total_laps}")


#Which tyres did each driver use, and for how many laps?
tyre_usage = laps.groupby(['Driver', 'Compound']).size().reset_index(name='Laps')


for driver in sorted(tyre_usage['Driver'].unique()):
    driver_tyres = tyre_usage[tyre_usage['Driver'] == driver]
    print(f"\n{driver}:")
    for _, row in driver_tyres.iterrows():
        print(f"  - {row['Compound']}: {row['Laps']} laps")


# STEP 6: Compare performance of different tyre compounds
print("\n" + "="*50)
print(" TYRE PERFORMANCE COMPARISON:")
print("="*50)

# Remove very slow laps (like pit stops or incidents)
valid_laps = laps[laps['LapTime'] < pd.Timedelta('0:02:00')]

# Calculate average lap time for each compound
tyre_performance = valid_laps.groupby('Compound')['LapTime'].agg([
    'count', 
    'mean',
    'min'
]).reset_index()

# Show the results
print("\nAverage lap times by compound:")
for _, row in tyre_performance.iterrows():
    if row['count'] > 5:  # Only show compounds with enough data
        avg_seconds = row['mean'].total_seconds()
        best_seconds = row['min'].total_seconds()
        print(f"  {row['Compound']}:")
        print(f"    Average: {avg_seconds:.3f}s")
        print(f"    Best: {best_seconds:.3f}s")
        print(f"    Samples: {row['count']} laps")



# Identify the fastest compound
if len(tyre_performance) > 0:
    fastest_compound = tyre_performance.loc[tyre_performance['mean'].idxmin()]
    print(f"\n FASTEST COMPOUND: {fastest_compound['Compound']}")
    print(f"   Average time: {fastest_compound['mean'].total_seconds():.3f}s")



# STEP 8: Look at how tyres wear out over time
print("\n" + "="*50)
print(" TYRE DEGRADATION ANALYSIS:")
print("="*50)

# For each compound, see how performance changes per stint
for compound in ['SOFT', 'MEDIUM', 'HARD']:
    compound_laps = laps[laps['Compound'] == compound]
    
    if len(compound_laps) > 10:  # Only analyze if we have enough data
        # Group by stint to see degradation
        stint_performance = compound_laps.groupby('Stint')['LapTime'].mean()
        
        print(f"\n{compound} Tyre:")
        for stint, avg_time in stint_performance.items():
            print(f"  Stint {stint}: {avg_time.total_seconds():.3f}s average")

print("\n" + "="*50)
print(" INSIGHT: Lower lap times = faster tyres")
print(" TIP: Softer tyres are faster but wear out quicker!")