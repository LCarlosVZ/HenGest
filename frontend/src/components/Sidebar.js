import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import LocalShippingIcon from '@mui/icons-material/LocalShipping';
import PeopleIcon from '@mui/icons-material/People';
import MedicalServicesIcon from '@mui/icons-material/MedicalServices';
import LogoutIcon from '@mui/icons-material/Logout';
import axios from "axios";

function Sidebar() {
  const [admin, setAdmin] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) return navigate("/login");

    axios.get("http://localhost:5000/perfil", {
      headers: { Authorization: `Bearer ${token}` }
    })
    .then(res => {
      if (res.data.administrador) setAdmin(res.data.administrador);
    })
    .catch(() => navigate("/login"));
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  const getInitials = (correo) => {
    if (!correo) return "";
    return correo.slice(0, 2).toUpperCase();
  };

  return (
    <div className="w-64 h-screen bg-blue-700 text-white fixed flex flex-col justify-between">
      <div>
        <h2 className="text-2xl font-bold p-6">HENGEST</h2>

        {admin && (
          <div className="flex items-center gap-3 px-4 mb-6">
            <div className="w-10 h-10 bg-white text-blue-700 rounded-full flex items-center justify-center font-bold">
              {getInitials(admin.correo)}
            </div>
            <span>{admin.correo}</span>
          </div>
        )}

        <nav className="flex flex-col gap-2 px-4">
          <Link to="/admin/proveedores" className="hover:bg-blue-600 p-2 rounded flex items-center gap-2">
            <LocalShippingIcon />
            Proveedores
          </Link>
          <Link to="/admin/avicultores" className="hover:bg-blue-600 p-2 rounded flex items-center gap-2">
            <PeopleIcon />
            Avicultores
          </Link>
          <Link to="/admin/veterinarios" className="hover:bg-blue-600 p-2 rounded flex items-center gap-2">
            <MedicalServicesIcon />
            Veterinarios
          </Link>
        </nav>
      </div>

      <div className="px-4 mb-4">
        <button
          onClick={handleLogout}
          className="w-full bg-red-600 hover:bg-red-500 p-2 rounded flex items-center justify-center gap-2"
        >
          <LogoutIcon />
          Cerrar sesión
        </button>
      </div>
    </div>
  );
}

export default Sidebar;


