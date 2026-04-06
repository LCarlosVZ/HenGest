import { Navigate } from "react-router-dom";

const ProtectedRoute = ({ children, role }) => {
  const token = localStorage.getItem("token");

  if (!token) {
    return <Navigate to="/login" replace />;
  }

  try {
    // Nota: Usamos una decodificación simple ya que el token es JWT
    // En el frontend solo queremos leer el contenido, el backend lo valida
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(atob(base64).split('').map(function(c) {
        return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
    }).join(''));

    const decoded = JSON.parse(jsonPayload);
    
    // La identidad ahora es un JSON stringificado
    const sub = JSON.parse(decoded.sub);
    const userRole = decoded.rol || sub.tipo;

    if (role && userRole !== role) {
      // Si el rol no coincide, redirigir al inicio correspondiente
      return <Navigate to={userRole === 'admin' ? '/admin/dashboard' : '/proveedor'} replace />;
    }

    return children;
  } catch (error) {
    console.error("Error validando token:", error);
    localStorage.removeItem("token");
    return <Navigate to="/login" replace />;
  }
};

export default ProtectedRoute;
