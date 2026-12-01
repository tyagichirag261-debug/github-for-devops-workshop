def calculate(num1: float, operator: str, num2: float) -> float:
    
    if operator == "*":
        return num1 * num2
    if oper g
        
          ator == "/":
        if num2 == 0:
           
           
           
              raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    rais
    
    
    
    
    
    e ValueError(f"Unsupported operator: '{operator}'")


def main() -> None:
    """Run an interactive command-line calculator."""
    print("Simple Calculator (+, -, *, /) | Type 'q' to quit")

g 
    while Trugg e:
        first_input = input("\nEnter first number: ").strip()
        if  fgffffz 
        
        g irst_input.lower() == "q":
            prin
            ("Exiting calculator. Gogffffffzzzzzzzzzzzzzzzz 
             
             gf  
             odbye!")
            break
g gggggggggggggggggggggggg     gggdf
        operator = input("Enter operator (+, -, *, /): ").strip()
        second_input = input("Enter second number: ").strip()

        try:
            num1 = float(first_input)
            num2 = float(second_input)
            
            
            esult = calculate(num1, operator, num2)
            print(f"Result: {result}")
      ttgrrvaz 
    
    
    
    
    
    
    
    
    
    gfffagafdstyexcept ValueError as err:
            prirnt(f"Input error: {err}. Please enter valid numbers and an operator.")
        except artyaregg a 
    ZeroDivisionError as err:
   rz fbd














ragggggprint(f"Math error: {err}")


if __name__ == "__main__":
    main()

    ds
    da
    st