// thực hiện những hành động, nhưng ko làm
// mà commit qua mutations
import axios from "axios"
import APIURL from "@/constraint"
const actions={
    incrementAsync({commit})
    {
        setTimeout(()=>{
            commit('increment')
        },2000)
    },
   async fetdataAPIProduct({commit}){
        try {
            const response=await axios.get(`${APIURL}/products`)
            commit('SET_PRODUCTS',response.data)
        } catch (error) {
            console.error("lỗi")
        }
    }
}
export default actions