import React, { useEffect, useState } from "react";
import axios from "axios";

const API_URL = "http://127.0.0.1:5000/avicultores";

function Avicultores() {
  const [avicultores, setAvicultores] = useState([]);
  const [nuevo, setNuevo] = useState({
    nombre: "",
    cedula: "",
    telefono: "",
    correo: "",
    lote_asignado: "",
    estado: "activo",
    experiencia: "",
  });

  const [editando, setEditando] = useState(null);
  const [modalAbierto, setModalAbierto] = useState(false);

  useEffect(() => {
    obtenerAvicultores();
  }, []);

  const obtenerAvicultores = async () => {
    const res = await axios.get(API_URL);
    setAvicultores(res.data);
  };

  const crearAvicultor = async (e) => {
    e.preventDefault();
    await axios.post(API_URL, nuevo);
    setNuevo({
      nombre: "",
      cedula: "",
      telefono: "",
      correo: "",
      lote_asignado: "",
      estado: "activo",
      experiencia: "",
    });
    obtenerAvicultores();
  };

  const eliminarAvicultor = async (id) => {
    await axios.delete(`${API_URL}/${id}`);
    obtenerAvicultores();
  };

  const abrirModal = (avicultor) => {
    setEditando(avicultor);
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
    obtenerAvicultores();
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center p-6">
      <h1 className="text-4xl font-bold text-blue-700 mb-8">
        Gestión de Avicultores – HENGEST
      </h1>

      {/* Formulario */}
      <form
        onSubmit={crearAvicultor}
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
          placeholder="Cédula"
          className="border p-2 rounded w-40"
          value={nuevo.cedula}
          onChange={(e) => setNuevo({ ...nuevo, cedula: e.target.value })}
        />
        <input
          type="text"
          placeholder="Teléfono"
          className="border p-2 rounded w-40"
          value={nuevo.telefono}
          onChange={(e) => setNuevo({ ...nuevo, telefono: e.target.value })}
        />
        <input
          type="email"
          placeholder="Correo"
          className="border p-2 rounded w-40"
          value={nuevo.correo}
          onChange={(e) => setNuevo({ ...nuevo, correo: e.target.value })}
        />
        <input
          type="text"
          placeholder="Lote asignado"
          className="border p-2 rounded w-40"
          value={nuevo.lote_asignado}
          onChange={(e) =>
            setNuevo({ ...nuevo, lote_asignado: e.target.value })
          }
        />

        <select
          className="border p-2 rounded w-32"
          value={nuevo.estado}
          onChange={(e) => setNuevo({ ...nuevo, estado: e.target.value })}
        >
          <option value="activo">Activo</option>
          <option value="inactivo">Inactivo</option>
        </select>

        <input
          type="text"
          placeholder="Experiencia"
          className="border p-2 rounded w-40"
          value={nuevo.experiencia}
          onChange={(e) =>
            setNuevo({ ...nuevo, experiencia: e.target.value })
          }
        />

        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Agregar
        </button>
      </form>

      {/* Tabla */}
      <div className="bg-white shadow-lg rounded-lg overflow-hidden w-full max-w-6xl">
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-blue-600 text-white">
              <th className="p-3">ID</th>
              <th className="p-3">Nombre</th>
              <th className="p-3">Cédula</th>
              <th className="p-3">Teléfono</th>
              <th className="p-3">Correo</th>
              <th className="p-3">Lote</th>
              <th className="p-3">Estado</th>
              <th className="p-3">Experiencia</th>
              <th className="p-3">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {avicultores.map((a) => (
              <tr key={a.id} className="border-b hover:bg-gray-50">
                <td className="p-3">{a.id}</td>
                <td className="p-3">{a.nombre}</td>
                <td className="p-3">{a.cedula}</td>
                <td className="p-3">{a.telefono}</td>
                <td className="p-3">{a.correo}</td>
                <td className="p-3">{a.lote_asignado}</td>
                <td className="p-3">{a.estado}</td>
                <td className="p-3">{a.experiencia}</td>
                <td className="p-3 flex gap-2">
                  <button
                    onClick={() => abrirModal(a)}
                    className="bg-yellow-500 text-white px-3 py-1 rounded hover:bg-yellow-600"
                  >
                    Editar
                  </button>
                  <button
                    onClick={() => eliminarAvicultor(a.id)}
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
              Editar Avicultor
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
                value={editando.cedula}
                onChange={(e) =>
                  setEditando({ ...editando, cedula: e.target.value })
                }
              />
              <input
                type="text"
                className="border p-2 rounded"
                value={editando.telefono}
                onChange={(e) =>
                  setEditando({ ...editando, telefono: e.target.value })
                }
              />
              <input
                type="email"
                className="border p-2 rounded"
                value={editando.correo}
                onChange={(e) =>
                  setEditando({ ...editando, correo: e.target.value })
                }
              />

              <input
                type="text"
                className="border p-2 rounded"
                value={editando.lote_asignado}
                onChange={(e) =>
                  setEditando({ ...editando, lote_asignado: e.target.value })
                }
              />

              <select
                className="border p-2 rounded"
                value={editando.estado}
                onChange={(e) =>
                  setEditando({ ...editando, estado: e.target.value })
                }
              >
                <option value="activo">Activo</option>
                <option value="inactivo">Inactivo</option>
              </select>

              <input
                type="text"
                className="border p-2 rounded"
                value={editando.experiencia}
                onChange={(e) =>
                  setEditando({ ...editando, experiencia: e.target.value })
                }
              />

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

export default Avicultores;

