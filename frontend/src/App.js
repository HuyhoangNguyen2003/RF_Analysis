import React, { useState } from 'react';
import UploadComponent from './components/UploadComponent'; 
import MapView from './components/MapView';
import './App.css';

function App() {
  const [driveData, setDriveData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  
  return (
    <div className="App">
      <header className="App-header">
        <h1>Drive Test Analysis</h1>
      </header>
      <main>
        <UploadComponent setData={setDriveData} setIsLoading={setIsLoading} />
        
        <div className="map-container">
          {isLoading && <p>Loading, please wait...</p>}
          
          {/*Hien thi map khi co data*/}
          {driveData && <MapView driveData={driveData} />}
        </div>
      </main>
    </div>
  );
}

export default App;
