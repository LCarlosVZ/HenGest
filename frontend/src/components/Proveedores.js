// src/components/Proveedores.js
import React, { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:5000/proveedores";

function Proveedores() {
  const [proveedores, setProveedores] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    contacto: "",
    direccion: "",
    calificacion: ""
  });

  // Obtener todos los proveedores al cargar
  useEffect(() => {
    obtenerProveedores();
  }, []);

  const obtenerProveedores = async () => {
    const res = await axios.get(API_URL);
    setProveedores(res.data);
  };

  const crearProveedor = async (e) => {
    e.preventDefault();
    if (!nuevo.nombre || !nuevo.contacto || !nuevo.direccion) return;
    await axios.post(API_URL, nuevo);
    setNuevo({ nombre: "", contacto: "", direccion: "", calificacion: "" });
    obtenerProveedores();
  };

  const eliminarProveedor = async (id) => {
    await axios.delete(`${API_URL}/${id}`);
    obtenerProveedores();
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h1>Gestión de Proveedores - HENGEST</h1>

      <form onSubmit={crearProveedor} style={{ marginBottom: "20px" }}>
        <input
          type="text"
          placeholder="Nombre"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
        />
        <input
          type="text"
          placeholder="Contacto"
          value={nuevo.contacto}
          onChange={(e) => setNuevo({ ...nuevo, contacto: e.target.value })}
        />
        <input
          type="text"
          placeholder="Dirección"
          value={nuevo.direccion}
          onChange={(e) => setNuevo({ ...nuevo, direccion: e.target.value })}
        />
        <input
          type="number"
          placeholder="Calificación"
          value={nuevo.calificacion}
          onChange={(e) => setNuevo({ ...nuevo, calificacion: e.target.value })}
        />
        <button type="submit">Agregar</button>
      </form>

      <table border="1" cellPadding="10">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Contacto</th>
            <th>Dirección</th>
            <th>Calificación</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {proveedores.map((p) => (
            <tr key={p.id}>
              <td>{p.id}</td>
              <td>{p.nombre}</td>
              <td>{p.contacto}</td>
              <td>{p.direccion}</td>
              <td>{p.calificacion}</td>
              <td>
                <button onClick={() => eliminarProveedor(p.id)}>Eliminar</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Proveedores;
