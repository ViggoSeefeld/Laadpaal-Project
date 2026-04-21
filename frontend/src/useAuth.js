export function useAuth() {
  function logout() {
    // If using API:
    // await fetch('/logout', { method: 'POST' })

    // Clear frontend auth (tokens etc.)
    localStorage.clear();
    sessionStorage.clear();

    // Redirect
    // window.location.href = '/auth';
  }

  return { logout };
}