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
    calificacion: "",
  });

  const [editando, setEditando] = useState(null);
  const [modalAbierto, setModalAbierto] = useState(false);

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

  const abrirModal = (proveedor) => {
    setEditando(proveedor);
    setModalAbierto(true);
  };

  const cerrarModal = () => {
    setEditando(null);
    setModalAbierto(false);
  };

  const guardarCambios = async (e) => {
    e.preventDefault();
    await axios.put(`${API_URL}/${editando.id}`, editando);
    cerrarModal();
    obtenerProveedores();
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center p-6">
      <h1 className="text-4xl font-bold text-blue-700 mb-8">
        Gestión de Proveedores – HENGEST
      </h1>

      {/* Formulario */}
      <form
        onSubmit={crearProveedor}
        className="flex flex-wrap gap-2 bg-white shadow-md p-4 rounded-lg mb-6"
      >
        <input
          type="text"
          placeholder="Nombre"
          className="border p-2 rounded w-40"
          value={nuevo.nombre}
          onChange={(e) => setNuevo({ ...nuevo, nombre: e.target.value })}
        />
        <input
          type="text"
          placeholder="Contacto"
          className="border p-2 rounded w-40"
          value={nuevo.contacto}
          onChange={(e) => setNuevo({ ...nuevo, contacto: e.target.value })}
        />
        <input
          type="text"
          placeholder="Dirección"
          className="border p-2 rounded w-40"
          value={nuevo.direccion}
          onChange={(e) => setNuevo({ ...nuevo, direccion: e.target.value })}
        />

        <select
          className="border p-2 rounded w-32"
          value={nuevo.calificacion}
          onChange={(e) => setNuevo({ ...nuevo, calificacion: e.target.value })}
        >
          <option value="">Calif.</option>
          {[1, 2, 3, 4, 5].map((n) => (
            <option key={n} value={n}>
              {n}
            </option>
          ))}
        </select>

        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden w-full max-w-5xl">
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-blue-600 text-white">
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Contacto</th>
              <th className="p-3">Dirección</th>
              <th className="p-3">Calificación</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {proveedores.map((p) => (
              <tr key={p.id} className="border-b hover:bg-gray-50">
                <td className="p-3">{p.id}</td>
                <td className="p-3">{p.nombre}</td>
                <td className="p-3">{p.contacto}</td>
                <td className="p-3">{p.direccion}</td>
                <td className="p-3">{p.calificacion}</td>
                <td className="p-3 flex gap-2">
                  <button
                    onClick={() => abrirModal(p)}
                    className="bg-yellow-500 text-white px-3 py-1 rounded hover:bg-yellow-600"
                  >
                    Editar
                  </button>
                  <button
                    onClick={() => eliminarProveedor(p.id)}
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

      {/* Modal */}
      {modalAbierto && (
        <div className="fixed inset-0 bg-black bg-opacity-40 flex justify-center items-center">
          <div className="bg-white p-6 rounded-lg shadow-lg w-96">
            <h2 className="text-xl font-bold mb-4 text-center">
              Editar Proveedor
            </h2>

            <form onSubmit={guardarCambios} className="flex flex-col gap-3">
              <input
                type="text"
                className="border p-2 rounded"
                value={editando.nombre}
                onChange={(e) =>
                  setEditando({ ...editando, nombre: e.target.value })
                }
              />
              <input
                type="text"
                className="border p-2 rounded"
                value={editando.contacto}
                onChange={(e) =>
                  setEditando({ ...editando, contacto: e.target.value })
                }
              />
              <input
                type="text"
                className="border p-2 rounded"
                value={editando.direccion}
                onChange={(e) =>
                  setEditando({ ...editando, direccion: e.target.value })
                }
              />
              <select
                className="border p-2 rounded"
                value={editando.calificacion}
                onChange={(e) =>
                  setEditando({ ...editando, calificacion: e.target.value })
                }
              >
                {[1, 2, 3, 4, 5].map((n) => (
                  <option key={n} value={n}>
                    {n}
                  </option>
                ))}
              </select>

              <div className="flex justify-between mt-3">
                <button
                  type="button"
                  onClick={cerrarModal}
                  className="bg-gray-400 text-white px-4 py-2 rounded hover:bg-gray-500"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
                >
                  Guardar
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      <footer className="mt-8 text-gray-600 text-sm">
        © 2025 <span className="font-semibold">HENGEST</span> — Desarrollado por{" "}
        <a href="#" className="text-blue-600 hover:underline">
          LCarlosVZ
        </a>
      </footer>
    </div>
  );
}

export default Proveedores;
