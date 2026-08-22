import { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";

function Signup() {
  const navigate = useNavigate();

  const [user, setUser] = useState({
    name: "",
    email: "",
    password: "",
  });

  function handleChange(event) {
    setUser({
      ...user,
      [event.target.name]: event.target.value,
    });
  }

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const response = await API.post("/signup", {
        name: user.name,
        email: user.email,
        password: user.password,
      });

      console.log("Signup response:", response.data);

      alert("Signup successful!");

      // After signup, go to login page
      navigate("/login");

    } catch (error) {
      console.error("Signup error:", error);

      alert(
        error.response?.data?.detail ||
        "Signup failed"
      );
    }
  };

  return (
    <div>
      <h1>Signup</h1>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          name="name"
          placeholder="Name"
          value={user.name}
          onChange={handleChange}
          required
        />

        <input
          type="email"
          name="email"
          placeholder="Email"
          value={user.email}
          onChange={handleChange}
          required
        />

        <input
          type="password"
          name="password"
          placeholder="Password"
          value={user.password}
          onChange={handleChange}
          required
        />

        <button type="submit">
          Signup
        </button>
      </form>
    </div>
  );
}

export default Signup;