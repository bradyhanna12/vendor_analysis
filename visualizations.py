import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

FILE_PATH = './data/cleaned_vendor_data.csv'
sns.set_theme(style='whitegrid')

def load_and_clean_data(filepath):
    # Clean up file
    df = pd.read_csv(filepath)
    df = df[df['VENDOR'].notna()]
    df = df[~df['VENDOR'].str.contains('#REF!', na=False)]
    df = df[df['VENDOR'] != 'MAX SCORE']

    #Simplify long question names
    questions_cols = df.columns[4:33]
    new_names = {old: f'Q{i+1}' for i, old in enumerate(questions_cols)}
    df = df.rename(columns=new_names)

    # Convert Strings to Numbers
    cols_to_fix = ['GENERAL QUESTIONS TOTAL SCORE'] + [col for col in new_names.values() if col in df.columns]

    for col in cols_to_fix:
        # errors='coerce' turns non-numbers into NaN (safe)
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Sort
    df = df.sort_values(by='GENERAL QUESTIONS TOTAL SCORE', ascending=False)

    return df

def plot_leaderboard(df):
    # Create the plot canvas
    plt.figure(figsize=(12, 8))

    # Plot the Top 15 Vendors
    sns.barplot(
        data=df.head(15),  # Only the top 15
        x='GENERAL QUESTIONS TOTAL SCORE',
        y='VENDOR',
        hue='VENDOR',      # Fixes the palette warning
        palette='viridis',
        legend=False
    )

    plt.title('Top 15 Vendors by Total Score', fontsize=16)
    plt.xlabel('Total Score')
    plt.ylabel('')  # Hide the "VENDOR" label since it's obvious
    plt.tight_layout()

    # Save it
    plt.savefig('./figures/vendor_rankings.png')

def plot_heatmap(df):
    # Heatmap
    heatmap_df = df.set_index('VENDOR')
    # Get questions columns
    q_data = heatmap_df.loc[:, 'Q1':'Q29']

    # Create heatmap for top 10
    plt.figure(figsize=(12,8))
    sns.heatmap(
        q_data.head(10),
        annot=True,
        cmap='RdYlGn',
        linewidths=.5,
        fmt='g'
    )

    plt.title('Score Breakdown: Top 10 Vendors vs. All Questions', fontsize=16)
    plt.xlabel('Question Number')
    plt.ylabel('')
    plt.tight_layout()

    plt.savefig('./figures/vendor_heatmap.png')

def plot_boxplot(df):
    melted_df = df.melt(
        id_vars=['VENDOR'],
        value_vars=[f'Q{i}' for i in range(1,30)],
        var_name = 'Question',
        value_name = 'Score'
    )

    plt.figure(figsize=(16,6))
    sns.boxplot(
        data=melted_df,
        x='Question',
        y='Score',
        color='skyblue'
    )
    plt.title('Score Distribution per Question (Easy vs Hard Questions)', fontsize=16)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('./figures/fairness_boxplot.png')

def plot_score_histogram(df):
    plt.figure(figsize=(10,6))

    sns.histplot(
        data=df,
        x='GENERAL QUESTIONS TOTAL SCORE',
        kde=True,
        bins=15,
        color='purple'
    )

    plt.title('Distribution of Vendor Scores')
    plt.xlabel('Total Score')
    plt.ylabel('Count of Vendors')

    plt.axvline(df['GENERAL QUESTIONS TOTAL SCORE'].mean(), color='k', linestyle='--', label='Average')
    plt.legend()
    plt.savefig('./figures/score_histogram.png')

def plot_correlation_matrix(df):
    q_data = df.loc[:, 'Q1':'Q29']

    corr = q_data.corr()

    plt.figure(figsize=(12,10))
    sns.heatmap(
        corr,
        cmap='coolwarm',
        center = 0, 
        linewidths=.5,
        cbar_kws={"shrink": .5}
    )

    plt.title('Question Correlation Matrix (Are Q1 and Q2 redundant?)')
    plt.savefig('./figures/correlation_matrix.png')

def main():
    if not os.path.exists('./figures'):
        os.makedirs('./figures')

    print("Loading and Cleaning Data...")
    main_df = load_and_clean_data(FILE_PATH)

    print("Generating Visualizations")
    plot_leaderboard(main_df)
    plot_heatmap(main_df)
    plot_boxplot(main_df)
    plot_score_histogram(main_df)
    plot_correlation_matrix(main_df)

    print("Check ./figures/ for the generated visualizations.")

if __name__ == '__main__':
    main()    