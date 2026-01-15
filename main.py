from PresentationLayer.menu_service import Menu

if __name__ == "__main__":
    # Example usage (adjust filenames to your project)
    m = Menu("ingredients.json", "dishes.json", "orders.json")
    m.run()