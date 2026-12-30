import { useState } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'

function App() {
  const[banda,setBanda]=useState('')
  const[recomendacao,setRecomendacao]=useState([])
  const[carregando,setCarregando]=useState(false)
  const[erro,setErro]=useState('')

  function buscar_banda(e){
    e.preventDefault()
      setCarregando(true)
      setRecomendacao([])
      setErro('')
    fetch("http://127.0.0.1:8000/recomendar",{
      method:"POST",
      headers:{
        'Content-type':'application/json'
      },
      body:JSON.stringify({"nome_banda":banda})
    })
        .then(async (response)=>{
            const data=  await response.json()
            if(!response.ok){
                throw new Error(data.detail || 'Erro ao encontrar banda')
            }
            return data
        })
        .then(data=>{
            setRecomendacao(data.recomendacoes || [])
        })
        .catch(error=>{
            setErro(error.message)
        })
        .finally(()=>{
            setCarregando(false)
        })
  }



  return (

    <>
        <div className={"container"}>
            <h1 className={"titulo"}>Rock & Metal Finder</h1>
            <p>Digite uma banda e descubra recomendações</p>

        </div>
        <form className={"form-busca"} onSubmit={buscar_banda}>
            <input type={"text"} placeholder={"Digite o nome da banda"} value={banda} onChange={(e)=>{setBanda(e.target.value)}}/>
            <button type={"submit"} disabled={carregando}>{carregando ? 'Buscando...':'Enviar'}</button>
        </form>
        {erro &&<p className={"erro"}>{erro}</p>}
        <div className={"grid-bandas"}>
        {recomendacao.map((item,index)=>(
            <div className={"card-banda"} key={index}>
                <h3>{item.nome_banda}</h3>
                <p>{item.subgenero} • <span className={"decada"}>{item.decada}</span></p>

            </div>
        ))}
            </div>

    </>
  )
}

export default App
