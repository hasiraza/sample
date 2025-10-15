import streamlit as slt
import pandas as pd
class details:
    def __init__(self):
        self.name=None
        self.age=None
        self.city=None
        self.gender=None
        self.des=None
        self.button=None
        self.df=None
    def fetching(self):
      self.df=pd.read_csv("Books.csv")  
      
        
    def forntend(self):
        slt.set_page_config(
            page_icon="😂",
            page_title="Lexintake"
        )
        slt.title("Lexiintake")
        self.name=slt.text_input("Enter your name",placeholder="Muhammad Umer Aslam")
        self.des=slt.text_area("Description")
        self.button=slt.button("Submit")
        if self.button:
            slt.balloons()
            slt.success("Sucessfully login")
            slt.dataframe(self.df)
            
            
    def main(self):
        self.fetching()
        self.forntend()
        
if __name__ == "__main__":
    agent=details()
    agent.main()
