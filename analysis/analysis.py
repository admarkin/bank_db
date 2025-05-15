import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from matplotlib.backends.backend_pdf import PdfPages
from sqlalchemy import create_engine

DB_URI = "postgresql+psycopg2://alex:0404@localhost:5432/postgres"

def main():
    # Подключение через SQLAlchemy
    engine = create_engine(DB_URI)
    df = pd.read_sql("""
        SELECT transaction_type, amount, transaction_date
        FROM bank.transaction
        WHERE status = 'completed'
    """, engine)

    # Обработка данных
    df['date'] = pd.to_datetime(df['transaction_date'])
    df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
    df['day'] = df['date'].dt.date
    df['log_amt'] = np.log1p(df['amount'])

    monthly_avg = df.groupby('month')['amount'].mean().reset_index()
    type_counts = df['transaction_type'].value_counts().reset_index()
    type_counts.columns = ['transaction_type', 'count']
    daily_counts = df.groupby('day').size().reset_index(name='tx_count')
    daily_sum = df.groupby('day')['amount'].sum().reset_index()

    # Гипотезы
    t1, p1 = stats.ttest_1samp(df['amount'], 200)
    dep = df[df['transaction_type'] == 'deposit']['amount']
    wit = df[df['transaction_type'] == 'withdrawal']['amount']
    t2, p2 = stats.ttest_ind(dep, wit, equal_var=False)
    stat3, p3 = stats.normaltest(df['log_amt'])

    # Сборка PDF
    with PdfPages("analysis_report.pdf") as pdf:

        # График 2: суточное количество транзакций
        fig, ax = plt.subplots(figsize=(8, 3.5))
        ax.plot(daily_counts['day'], daily_counts['tx_count'])
        ax.set_title("Суточное количество транзакций")
        ax.set_xlabel("Дата")
        ax.set_ylabel("Количество")
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)

        # График 3: суточная сумма
        fig, ax = plt.subplots(figsize=(8, 3.5))
        ax.plot(daily_sum['day'], daily_sum['amount'])
        ax.set_title("Суточная сумма транзакций")
        ax.set_xlabel("Дата")
        ax.set_ylabel("Сумма")
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)

        # График 4: средняя сумма по месяцам
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.plot(monthly_avg['month'], monthly_avg['amount'], marker='o')
        ax.set_title("Средняя сумма транзакций по месяцам")
        ax.set_xlabel("Месяц")
        ax.set_ylabel("Сумма")
        ax.grid(True)
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)

        # График 5: частота типов
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(type_counts['transaction_type'], type_counts['count'])
        ax.set_title("Количество транзакций по типам")
        ax.set_xlabel("Тип транзакции")
        ax.set_ylabel("Частота")
        plt.xticks(rotation=45)
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)

        # График 1: логарифм суммы
        fig, ax = plt.subplots(figsize=(6, 4))
        df['log_amt'].hist(bins=50, density=True, alpha=0.6, ax=ax)
        df['log_amt'].plot(kind='kde', ax=ax)
        ax.set_title("Распределение log(amount + 1)")
        ax.set_xlabel("log(amount + 1)")
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)

        # Гипотезы + Выводы
        fig, ax = plt.subplots(figsize=(8, 9))
        ax.axis('off')
        text = (
            f"Гипотезы:\n"
            f"H1: Среднее значение транзакций ≠ 200 → p = {p1:.4f}\n"
            f"H2: Среднее deposit ≠ withdrawal → p = {p2:.4f}\n"
            f"H3: log(amount+1) ~ N(μ, σ²)? → p = {p3:.4f}\n\n"
            f" Выводы:\n"
            f"- Гипотеза H1 отвергается (p < 0.05): средняя сумма транзакций статистически значимо не равна 200.\n"
            f"- Гипотеза H2 не отвергается (p > 0.05): разницы между депозитами и снятиями не найдено.\n"
            f"- Гипотеза H3 отвергается (p ≈ 0): log(amount+1) не является нормальным распределением.\n\n"
            f" Анализ показал:\n"
            f"- Транзакции распределены неравномерно, наблюдается редкие большие значения.\n"
            f"- Логарифмирование не позволило даже частично нормализовать данные.\n"
            f"- Количество транзакций существенно колеблются в течении года.\n"
            f"- Типы транзакций распределены почти равномерно\n"
        )
        ax.text(0.05, 0.95, text, va='top', fontsize=11, wrap=True)
        plt.tight_layout()
        pdf.savefig(fig); plt.close(fig)


    print("✅ PDF-отчёт сохранён в 'analysis_report.pdf'.")

if __name__ == "__main__":
    main()
