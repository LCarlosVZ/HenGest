import React, { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:5000/veterinarios";

function Veterinarios() {
  const [veterinarios, setVeterinarios] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    cedula: "",
    telefono: "",
    correo: "",
    especialidad: "",
    estado: "activo",
  });

  useEffect(() => {
    obtenerVeterinarios();
  }, []);

  const obtenerVeterinarios = async () => {
    const res = await axios.get(API_URL);
    setVeterinarios(res.data);
  };

  const crearVeterinario = async (e) => {
    e.preventDefault();
    await axios.post(API_URL, nuevo);
    setNuevo({
      nombre: "",
      cedula: "",
      telefono: "",
      correo: "",
      especialidad: "",
      estado: "activo",
    });
    obtenerVeterinarios();
  };

  const eliminarVeterinario = async (id) => {
    await axios.delete(`${API_URL}/${id}`);
    obtenerVeterinarios();
  };

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-4xl font-bold text-green-700 mb-6 text-center">
        Gestión de Veterinarios – HENGEST
      </h1>

      {/* Formulario */}
      <form
        onSubmit={crearVeterinario}
        className="bg-white shadow-md rounded-lg p-4 flex flex-wrap gap-2 mb-6"
      >
        <input className="input" placeholder="Nombre"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
        />
        <input className="input" placeholder="Cédula"
          value={nuevo.cedula}
          onChange={(e) => setNuevo({ ...nuevo, cedula: e.target.value })}
        />
        <input className="input" placeholder="Teléfono"
          value={nuevo.telefono}
          onChange={(e) => setNuevo({ ...nuevo, telefono: e.target.value })}
        />
        <input className="input" placeholder="Correo"
          value={nuevo.correo}
          onChange={(e) => setNuevo({ ...nuevo, correo: e.target.value })}
        />
        <input className="input" placeholder="Especialidad"
          value={nuevo.especialidad}
          onChange={(e) => setNuevo({ ...nuevo, especialidad: e.target.value })}
        />

        <select
          className="input"
          value={nuevo.estado}
          onChange={(e) => setNuevo({ ...nuevo, estado: e.target.value })}
        >
          <option value="activo">Activo</option>
          <option value="inactivo">Inactivo</option>
        </select>

        <button className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden">
        <table className="w-full">
          <thead className="bg-green-600 text-white">
            <tr>
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Cédula</th>
              <th className="p-3">Teléfono</th>
              <th className="p-3">Correo</th>
              <th className="p-3">Especialidad</th>
              <th className="p-3">Estado</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {veterinarios.map((v) => (
              <tr key={v.id} className="border-b hover:bg-gray-50">
                <td className="p-3">{v.id}</td>
                <td className="p-3">{v.nombre}</td>
                <td className="p-3">{v.cedula}</td>
                <td className="p-3">{v.telefono}</td>
                <td className="p-3">{v.correo}</td>
                <td className="p-3">{v.especialidad}</td>
                <td className="p-3">{v.estado}</td>
                <td className="p-3">
                  <button
                    onClick={() => eliminarVeterinario(v.id)}
                    className="bg-red-600 text-white px-3 py-1 rounded hover:bg-red-700"
                  >
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default Veterinarios;
