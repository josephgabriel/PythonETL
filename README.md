# 🔄 ETL – Extract, Transform, Load

O pipeline ETL contido no arquivo **etl.py** executa três etapas principais:

### **✔ Extract (Extração)**
Lê um arquivo CSV contendo dados de vendas:

- id  
- produto  
- quantidade  
- preço  
- data_venda  

### **✔ Transform (Transformação)**
São aplicadas:
- Limpeza das colunas  
- Conversão de tipos  
- Criação da coluna `faturamento` (`quantidade * preço`)  
- Ajustes de data  

### **✔ Load (Carga)**
Os dados transformados são carregados em um banco SQLite (**vendas.db**)  
e ficam prontos para consultas via API.

---

# 🌐 API de Vendas (FastAPI)

A API permite consultar os dados já transformados.

Arquivo principal: **fastapi_etl/main.py**

### Endpoints:

### **GET /**
Retorna status da API.

### **GET /vendas**
Retorna todas as linhas da tabela de vendas.

### **GET /vendas/{produto}**
Retorna apenas vendas de um produto específico.  
Exemplos:
- `/vendas/Pizza`
- `/vendas/Sushi`
- `/vendas/Burger`