from flask import Flask,  render_template ,request
import pickle
import numpy as np




app=Flask(__name__)




def prediction(list):
    filename='model/predictor.pickle'
    with open(filename,'rb') as f :
        model=pickle.load(f)
    pred_value=model.predict([list])
    return pred_value



@app.route('/',methods=['POST','GET'])

def index():
  pred=0
  if request.method=='POST':
     ram=request.form['ram']
     weight=request.form['weight']
     company=request.form['company']
     typename=request.form['typename']
     opsys=request.form['opsys']
     cpuname=request.form['cpuname']
     gpuname=request.form['gpuname']
     touchscreen = request.form.get('touchscreen', 'no')  
     ips = request.form.get('ips', 'no')     
     feature_list=[]
     feature_list.append(int(ram))
     feature_list.append(float(weight))
     feature_list.append(len(touchscreen))
     feature_list.append(len(ips))
    
     company_list=['acer','apple','asus','dell','hp','lenovo','other','msi','toshiba']
     typename_list=['2in1converible','gaming','netbook','notebook','ultrabook','workstation']
     opsys_list=['linux','mac','other','windows']
     cpu_list=['amd','intelcorei3','intelcorei5','intelcorei7','other']
     gpu_list=['amd','intel','nvidia']

    


     def traverse(list,value):
         for item in list:
             if item==value:
                 feature_list.append(1)
             else:
                 feature_list.append(0)
     traverse(company_list,company)
     traverse(typename_list,typename)
     traverse(opsys_list,opsys)
     traverse(cpu_list,cpuname)
     traverse(gpu_list,gpuname)
     
     pred=prediction(feature_list)*363.22
     pred=np.round(pred)
     




      
    
             
        
              
           
        


     
  return render_template("index.html",pred=pred)
if __name__=="__main__":
    app.run(debug=True,port=5500)


