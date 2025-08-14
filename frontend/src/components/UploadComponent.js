import React, { useState } from 'react'; 
import axios from 'axios';

function UploadComponent({ setData, setIsLoading }) {
    const [selectedFile, setSelectedFile] = useState(null);
    
    const handleFileSelect = (event) => {
        setSelectedFile(event.target.files[0]);
    }
    
    const handleFileUpload = async () => {
        if (!selectedFile) {
            alert("Chon file!"); 
            return;
        }
        
        setIsLoading(true); 
        const formData = new FormData(); 
        formData.append("file", selectedFile); 
        
        try {
            const response = await axios.post("http://localhost:8000/api/analysis/upload/", formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            });
            
            setData(response.data);
            
        } catch (error) {
          console.error("Loi khi upload file:", error); 
          alert("Upload file loi. Kiem tra lai bang Console de biet them chi tiet.");
        } finally {
          setIsLoading(false); 
        }
    };
    
    return (
        <div>
            <h3>Select Datasheet</h3>
            <input type ="file" onChange={handleFileSelect} />
            <button onClick={handleFileUpload}>Upload and Analyze</button>
        </div>
    );
}

export default UploadComponent;
            
