```mermaid
flowchart LR
    subgraph Sources ["Sources"]
        direction TB
        POS["POS System\n(Point of Sale)"]
        CRM["CRM System"]
        INV["Inventory System"]
    end

    subgraph Bronze ["Bronze Layer (Raw Landing)"]
        direction TB
        B_Trans["transactions_raw"]
        B_Cust["customers_raw"]
        B_Prod["products_raw"]
    end

    subgraph Silver ["Silver Layer (Cleaned & Standardized)"]
        direction TB
        S_Trans["transactions_clean"]
        S_Cust["customers_clean"]
        S_Prod["products_clean"]
    end

    subgraph Gold ["Gold Layer (Business Metrics)"]
        direction TB
        G_Sales["daily_sales_by_category"]
        G_Returns["returns_rate"]
        G_Cohort["customer_cohort_summary"]
    end

    subgraph Consumers ["Consumers"]
        direction TB
        C_Dash["Weekly Sales Dashboard\n(Streamlit app)"]
        C_Fin["Finance Report API\n(FastAPI)"]
        C_PPT["Executive PowerPoint\n(Automated Report)"]
    end

    %% Styling classes
    classDef sourceStyle fill:#d0e1fd,stroke:#1d4ed8,stroke-width:2px,color:#1e3a8a;
    classDef bronzeStyle fill:#ffedd5,stroke:#c2410c,stroke-width:2px,color:#7c2d12;
    classDef silverStyle fill:#f1f5f9,stroke:#475569,stroke-width:2px,color:#0f172a;
    classDef goldStyle fill:#fef9c3,stroke:#ca8a04,stroke-width:2px,color:#713f12;
    classDef consumerStyle fill:#dcfce7,stroke:#15803d,stroke-width:2px,color:#14532d;

    class POS,CRM,INV sourceStyle;
    class B_Trans,B_Cust,B_Prod bronzeStyle;
    class S_Trans,S_Cust,S_Prod silverStyle;
    class G_Sales,G_Returns,G_Cohort goldStyle;
    class C_Dash,C_Fin,C_PPT consumerStyle;

    %% Lineage Arrows with Transformation Labels
    POS -->|ingest| B_Trans
    CRM -->|ingest| B_Cust
    INV -->|ingest| B_Prod

    B_Trans -->|clean| S_Trans
    B_Cust -->|clean| S_Cust
    B_Prod -->|clean| S_Prod

    S_Trans -->|aggregate| G_Sales
    S_Trans -->|aggregate| G_Returns
    S_Trans -->|aggregate| G_Cohort
    S_Cust -->|aggregate| G_Cohort
    S_Prod -->|aggregate| G_Sales

    G_Sales -->|serve| C_Dash
    G_Returns -->|serve| C_Dash
    G_Sales -->|serve| C_Fin
    G_Cohort -->|serve| C_Fin
    G_Returns -->|serve| C_PPT
```
