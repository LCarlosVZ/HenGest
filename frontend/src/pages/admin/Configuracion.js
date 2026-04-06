import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useNavigate } from "react-router-dom";

function Configuracion() {
  const [config, setConfig] = useState({ nombre_sistema: "", email_contacto: "" });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const cargarConfig = async () => {
      try {
        setLoading(true);
        const res = await api.get("/configuracion");
        if (res.data) {
          setConfig({
            nombre_sistema: res.data.nombre_sistema || "",
            email_contacto: res.data.email_contacto || ""
          });
        }
        setError(null);
      } catch (err) {
        if (err.response && err.response.status === 401) {
          localStorage.removeItem("token");
          navigate("/login");
        } else {
          setError("Error al cargar la configuración");
        }
      } finally {
        setLoading(false);
      }
    };
    cargarConfig();
  }, [navigate]);

  const handleChange = (e) => {
    setConfig({ ...config, [e.target.name]: e.target.value });
  };

  const handleGuardar = async (e) => {
    e.preventDefault();
    try {
      setSuccess(null);
      setError(null);
      await api.put("/configuracion", config);
      setSuccess("Configuración guardada exitosamente");
    } catch (err) {
      if (err.response && err.response.status === 401) {
        localStorage.removeItem("token");
        navigate("/login");
      } else {
        setError("Error al guardar la configuración");
      }
    }
  };

  if (loading) return <div className="p-6 text-gray-500">Cargando configuración...</div>;

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-blue-800 mb-6">Configuración del Sistema</h1>
      {error && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md">{error}</div>}
      {success && <div className="mb-4 p-3 bg-green-100 text-green-700 rounded-md">{success}</div>}
      
      <div className="bg-white rounded-lg shadow p-6 max-w-lg">
        <form onSubmit={handleGuardar}>
          <div className="mb-4">
            <label className="block text-gray-700 font-bold mb-2">Nombre del Sistema</label>
            <input 
              type="text" 
              name="nombre_sistema" 
              value={config.nombre_sistema} 
              onChange={handleChange} 
              className="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring focus:border-blue-500"
              required 
            />
          </div>
          <div className="mb-6">
            <label className="block text-gray-700 font-bold mb-2">Email de Contacto</label>
            <input 
              type="email" 
              name="email_contacto" 
              value={config.email_contacto} 
              onChange={handleChange} 
              className="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring focus:border-blue-500"
              required 
            />
          </div>
          <button 
            type="submit" 
            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
          >
            Guardar Cambios
          </button>
        </form>
      </div>
    </div>
  );
}

export default Configuracion;
