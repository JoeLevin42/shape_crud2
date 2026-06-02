

from shape_manager import ShapeManager

def main():
    manager = ShapeManager()
    is_run = True
    
    while is_run:
        print("\n--- Shape Management System ---")
        print("1. Add shape")
        print("2. Show all shapes")
        print("3. Update shape")
        print("4. Delete shape")
        print("5. Exit")
        
        user_input = input("\nEnter your choice: ").strip()
        
        try:
            match user_input:
                case "1":
                    get_shape_name = input("Enter shape name (circle, square, rectangle): ").strip().lower()
                    get_param = input("Enter params (if two, separate with ','): ")
                    
                    param_list = [int(p.strip()) for p in get_param.split(",")]
                    manager.create_shape(get_shape_name, *param_list)
                    print(f"{get_shape_name.capitalize()} created successfully!")
                
                case "2":
                    shapes_list = manager.get_all_shapes()
                    if not shapes_list:
                        print("No shapes found in the system.")
                    else:
                        for shape in shapes_list:
                            print(shape)
                
                case "3":
                    get_id = input("Enter shape id: ")
                    new_values = input("Enter your new inputs (if more than one, separate with ','): ")
                    
                    shape_id = int(get_id.strip())
                    values_valid = [int(p.strip()) for p in new_values.split(",")]
                    
                    manager.update_shape(shape_id, *values_valid)
                
                case "4":
                    get_id = input("Enter shape id: ")
                    shape_id = int(get_id.strip())
                    
                    manager.delete_shape(shape_id)
                
                case "5":
                    print("Exiting the system. Goodbye!")
                    is_run = False 
                    
                case _:
                    print("Invalid choice. Please select a number between 1 and 5.")
                    
        except ValueError:
            print("Error: Invalid input! Please make sure you enter numbers where required.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()