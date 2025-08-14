import React, { useEffect, useRef } from 'react'; // Thêm useEffect và useRef
import { MapContainer, TileLayer, CircleMarker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css'; // Đảm bảo CSS được import

// Hàm getColor của bạn giữ nguyên
const getColor = (rsrp) => {
  if (rsrp > -95) return 'green';
  if (rsrp > -110) return 'yellow';
  return 'red';
};

function MapView({ driveData }) {
  const mapRef = useRef(null); // Tạo một tham chiếu để giữ đối tượng bản đồ

  const initialCenter = driveData.length > 0
    ? [driveData[0].Latitude, driveData[0].Longitude]
    : [10.7769, 106.6954];

  // Hook này sẽ chạy sau khi component đã render
  useEffect(() => {
    const map = mapRef.current;
    if (map) {
      // Dùng một độ trễ nhỏ để đảm bảo container đã có kích thước
      const timer = setTimeout(() => {
        map.invalidateSize(); // Ra lệnh cho bản đồ kiểm tra lại kích thước và vẽ lại
      }, 100);

      // Dọn dẹp timer khi component bị hủy
      return () => clearTimeout(timer);
    }
  }, [driveData]); // Chạy lại hiệu ứng này mỗi khi dữ liệu thay đổi

  return (
    <MapContainer
      center={initialCenter}
      zoom={15}
      style={{ height: '600px', width: '100%' }}
      ref={mapRef} // Gán tham chiếu vào MapContainer
    >
      <TileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
      />
      
      {driveData.map((point, index) => {
        const rsrp = point['RSRP (dBm)'];
        return (
          <CircleMarker
            key={index}
            center={[point.Latitude, point.Longitude]}
            pathOptions={{ color: getColor(rsrp) }}
            radius={6}
          >
            <Popup>
              <b>RSRP:</b> {rsrp} dBm <br />
              <b>SINR:</b> {point['SINR (dB)']} dB
            </Popup>
          </CircleMarker>
        );
      })}
    </MapContainer>
  );
}

export default MapView;
