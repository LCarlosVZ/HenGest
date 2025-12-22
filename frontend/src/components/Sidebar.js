import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <div className="w-64 h-screen bg-blue-700 text-white fixed">
      <h2 className="text-2xl font-bold p-6">HENGEST</h2>

      <nav className="flex flex-col gap-2 px-4">
        <Link to="/admin/proveedores" className="hover:bg-blue-600 p-2 rounded">
          Proveedores
        </Link>
        <Link to="/admin/avicultores" className="hover:bg-blue-600 p-2 rounded">
          Avicultores
        </Link>
        <Link to="/admin/veterinarios" className="hover:bg-blue-600 p-2 rounded">
          Veterinarios
        </Link>
      </nav>
    </div>
  );
}

export default Sidebar;
