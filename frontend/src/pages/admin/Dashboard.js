import React, { useEffect, useState } from "react";
import api from "../../services/api";

function Dashboard() {
  const [estado, setEstado] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) return window.location.href = "/login";

    api.get("/admin/estado")
      .then(res => {
        if (res.data.success) setEstado(res.data.data);
      })
      .catch(err => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="p-6">Cargando dashboard...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Tarjetas de estadísticas */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-gray-500">Proveedores</h3>
          <p className="text-3xl font-bold">{estado?.registros?.proveedores || 0}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-gray-500">Avicultores</h3>
          <p className="text-3xl font-bold">{estado?.registros?.avicultores || 0}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-gray-500">Veterinarios</h3>
          <p className="text-3xl font-bold">{estado?.registros?.veterinarios || 0}</p>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;