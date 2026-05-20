import { shallowMount } from '@vue/test-utils'
import { describe, it, expect, vi } from 'vitest'
import UserManagement from '../src/pages/UserManagement.vue' 
import Laadpaalbeheer from '../src/pages/Home.vue' 

// We mocken de fetch wereldwijd (sabotage voorbereiden)
global.fetch = vi.fn()

describe('Robuustheid & Foutafhandeling (API Tests)', () => {

  it('UserManagement crasht niet, maar toont veilige foutmelding bij API falen', async () => {
    // 1. SABOTEER: We forceren dat de fetch een fout teruggeeft
    fetch.mockRejectedValueOnce(new Error('Network offline'))

    // 2. ACTIE: We laden het component virtueel in
    const wrapper = shallowMount(UserManagement)

    // We wachten heel even tot Vue de fetch in onMounted heeft afgerond
    await new Promise(resolve => setTimeout(resolve, 50))

    // 3. CHECK: We verwachten dat de html jouw veilige tekst bevat
    expect(wrapper.text()).toContain('Geen gebruikers gevonden of backend staat uit.')
  })

  it('Laadpaalbeheer crasht niet, maar toont veilige foutmelding bij API falen', async () => {
    // 1. SABOTEER: Forceer weer een netwerkfout
    fetch.mockRejectedValueOnce(new Error('Network offline'))

    // 2. ACTIE: Laad het laadpalen component in
    const wrapper = shallowMount(Laadpaalbeheer)

    // Wacht op de catch
    await new Promise(resolve => setTimeout(resolve, 50))

    // 3. CHECK: Verwacht dat jouw fallback data verschijnt
    expect(wrapper.text()).toContain('Geen laadpalen gevonden of backend staat uit.')
  })

})