<template>
  <div>
    <p>Giá trị đếm:{{count}}</p>
    <p>Tên:{{name}}</p>
    <p>Đếm * 2={{tinhcount}}</p>
    <button @click="increment">Count++</button>
    <button @click="changename">Thay đổi name</button>
    <button @click="incrementAsync">Count++Async</button>
    <p v-for="item in products" :key="item.id">{{item.name}}</p>
  </div>
</template>

<script>
import { mapActions, mapGetters, mapMutations } from 'vuex'
// import { mapState } from 'vuex'
export default {
  data(){
    return{
      newname:"Update Vuex"
    }
  },
  computed:{
    // c1: lấy dữ liệu từ state
    // count()
    // {
    //   return this.$store.state.count
    // },
    // name()
    // {
    //   return this.$store.state.name
    // }
    // c2: spread ...mapState(['tt'])
    // ...mapState(['count','name'])
    //c1: lấy dữ liệu từ getter
    // count()
    // {
    //   return this.$store.getters.count
    // },
    // name()
    // {
    //   return this.$store.getters.name
    // },
    // tinhcount()
    // {
    //   return this.$store.getters.tinhcount
    // }
    // c2: sử dụng ...mapGetters(['tt','pt'])
    ...mapGetters(['count','name','tinhcount','products'])
  },
  methods:{
    // c1:dùng mutation
    // increment()
    // {
    //   this.$store.commit('increment')
    // },
    // changename()
    // {
    //   this.$store.commit('setName',this.newname)
    // },
    ...mapMutations(['increment','setName']),
    changename()
    {
      this.setName(this.newname)
    },
    // dùng actions
    // incrementAsync()
    // {
    //   this.$store.dispatch('incrementAsync')
    // }
    ...mapActions(['incrementAsync','fetdataAPIProduct'])
  },
  created(){
    this.fetdataAPIProduct()
  }
}
</script>

<style>

</style>