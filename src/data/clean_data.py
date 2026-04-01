def clean_data(df):
    print("Cleaning Data")
    df = df.copy()

    df.fillna(0,inplace=True)

    df['total_runs'] = df['runs_off_bat']+df['extras']
    df['is_wicket'] = df['player_dismissed'].apply(lambda x: 0 if x==0 else 1)

    df['over'] = df['ball'].astype(str).str.split('_').str[0].astype(int)

    df = df.sort_values(['match_id','innings','balls'])

    print("Cleaning Completed")
    return df