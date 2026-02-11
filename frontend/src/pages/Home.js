import { Link } from "react-router-dom";

function Home() {
  return (
    <div className="min-h-screen flex flex-col justify-center items-center bg-gray-100">
      <h1 className="text-4xl font-bold text-blue-700 mb-4">
        Sistema HENGEST
      </h1>

      <p className="text-gray-700 mb-8 text-center max-w-md">
        Plataforma para la gestión administrativa de avicultores,
        proveedores y veterinarios.
      </p>

      <Link
        to="/login"
        className="bg-blue-600 text-white px-6 py-3 rounded hover:bg-blue-700"
      >
        Iniciar sesión
      </Link>

      <footer className="mt-10 text-sm text-gray-500">
        © 2026 HENGEST — Desarrollado por LCarlosVZ
      </footer>
    </div>
  );
}

export default Home;
