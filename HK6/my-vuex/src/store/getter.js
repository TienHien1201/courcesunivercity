// lấy dữ liệu từ state và làm việc như
//computed
const getters={
    // lấy dữ liệu từ state
    count:state=>state.count,
    name:state=>state.name,
    products:state=>state.products,
    // sử dụng như computed
    tinhcount(state)
    {
        return state.count*2
    }

}
export default getters