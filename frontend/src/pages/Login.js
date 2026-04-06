import { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

const API_URL = "http://127.0.0.1:5000/login";

function Login() {
  const [correo, setCorreo] = useState("");
  const [password, setPassword] = useState("");
  const [tipo, setTipo] = useState("admin");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const iniciarSesion = async (e) => {
    e.preventDefault();
    setError("");

    try {
      const res = await axios.post(API_URL, {
        correo,
        password,
        tipo
      });

      // 🔐 GUARDAR CORRECTAMENTE
      localStorage.setItem("token", res.data.token);
      localStorage.setItem(
        "usuario",
        JSON.stringify(res.data.usuario || res.data.administrador)
      );

      navigate(tipo === "admin" ? "/admin" : `/${tipo}`);
    } catch (err) {
      console.error(err);
      setError("Credenciales incorrectas");
    }
  };

  return (
    <div className="min-h-screen flex justify-center items-center bg-gray-100">
      <form
        onSubmit={iniciarSesion}
        className="bg-white p-8 rounded-lg shadow-lg w-96"
      >
        <h2 className="text-2xl font-bold text-center mb-6 text-blue-700">
          Iniciar sesión
        </h2>

        {error && (
          <p className="bg-red-100 text-red-600 p-2 mb-4 text-center rounded">
            {error}
          </p>
        )}

        <input
          type="email"
          placeholder="Correo"
          className="border p-2 rounded w-full mb-4"
          value={correo}
          onChange={(e) => setCorreo(e.target.value)}
          required
        />
        
        <select
          className="border p-2 rounded w-full mb-4"
          value={tipo}
          onChange={(e) => setTipo(e.target.value)}
        >
          <option value="admin">Administrador</option>
          <option value="proveedor">Proveedor</option>
          <option value="veterinario">Veterinario</option>
          <option value="avicultor">Avicultor</option>
        </select>

        <input
          type="password"
          placeholder="Contraseña"
          className="border p-2 rounded w-full mb-6"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />

        <button
          type="submit"
          className="bg-blue-600 text-white w-full py-2 rounded hover:bg-blue-700"
        >
          Entrar
        </button>
      </form>
    </div>
  );
}

export default Login;

