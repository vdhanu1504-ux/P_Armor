import { NavLink } from 'react-router-dom'
import { navItems } from '../routes'

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <h2>ARMOR</h2>
      <nav>
        {navItems.map((item) => (
          <NavLink key={item.path} to={item.path} className="nav-link">
            {item.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}