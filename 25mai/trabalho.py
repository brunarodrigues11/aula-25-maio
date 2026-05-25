import pandas as pd

df = pd.read_csv('game_dataset.csv')

print('Tipos de dados:')
print(df.dtypes, '\n')

print('Dimensões iniciais: ')
print(df.shape, '\n')

df_novo = df.drop('Vendas Globais', axis=1)
df_novo = df.drop('Preço', axis=1)

print('--- Removendo as colunas "Vendas Globais" e "Preço" ---')
print(df_novo)
print(df_novo.shape, '\n')

print('Dados faltantes:')
print(df.isnull().sum(),'\n')

print('Dados duplicados:')
print(df.duplicated().sum(), '\n')

df_limpo = df.dropna()

print('Novas dimensões sem as linhas faltantes:')
print(df_limpo.shape, '\n')

df_limpo = df_limpo.drop_duplicates()

print('--- Novas dimensões sem duplicatas e faltantes ')
print(df_limpo.shape, '\n')

linhas_vazias = df['Idade Recomendada'].isna()
moda_idade = df['Idade Recomendada'].mode()[0]
df['Idade Recomendada'] = df['Idade Recomendada'].fillna(moda_idade)
df.loc[linhas_vazias, 'Idade Recomendada'] = df.loc[linhas_vazias, 'Idade Recomendada'].fillna(moda_idade)
linhas_alteradas = df.loc[linhas_vazias, ['Idade Recomendada']]

# escolhi moda por serem valores próximos e também por ser idade
print('--- Preenchendo dados da coluna "Idade Recomendada" com moda ---')
print(linhas_alteradas)


linhas_nulas = df['Classificação de Usuários'].isna()
mediana_Classificação_de_Usuários = df['Classificação de Usuários'].median()
df['Classificação de Usuários'] = df['Classificação de Usuários'].fillna(mediana_Classificação_de_Usuários)
linhas_modificadas = df.loc[linhas_nulas, ['Nome do Jogo', 'Classificação de Usuários']]

# escolhi mediana por serem valores muito distantes entre si
print('--- Preenchendo dados da coluna "Classificação de Usuários" com mediana ---')
print(linhas_modificadas)