from parser import parser
from db_config import create_table_category,insert_into_category
def main():
    url = "https://www.reedmfgco.com/en/products/cutters-and-cutter-wheels/quick-release-tubing-cutters"
    # url = "https://www.reedmfgco.com/en/products/plastic-pipe-tools/quick-release-tubing-cutters-for-plastic-pipe"
    create_table_category()
    data = parser(url)
    insert_into_category(data)

if __name__ == "__main__":
    main()