'use client'

import styles from './page.module.css'
import { useState, useEffect } from 'react'
import axios from 'axios'
import { useRouter } from 'next/navigation'
import { useImmer } from 'use-immer';
import { getInitialUser, pageHome, statusList, categoryList, subCategoryList } from '../lib/actions'
import Link from 'next/link'


export default function Page() {
    const [isMounted, setIsMounted] = useState(false)

    const [inputSearch, setInputSearch] = useState("")
    const [configureSearch, setConfigureSearch] = useState(false)
    
    const [searchButton, setSearchButton] = useState("")
    const [category, setCategory] = useState("")
    const [status, setStatus] = useState("")
    const [subCategory, setSubCategory] = useState("")
    const [selectedCategory, setSelectedCategory] = useState("")
    const [selectedStatus, setSelectedStatus] = useState("")
    const [selectedSubCategory, setSelectedSubCategory] = useState("")
    const [listCategory, setListCategory] = useState([])
    const [listStatus, setListStatus] = useState([])
    const [listSubCategory, setListSubCategory] = useState([])

    const [buttonOn, setButtonOn] = useState(false)
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "" })
    const [main, setMain] = useImmer([])

    const handleHome = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    const response = await pageHome()
    setMain(response.data)
    }

    const handleSearch = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        setButtonOn(!buttonOn)
        
    }

    const getStatusList = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const response = await statusList()
        setListStatus(response.data)
    }

    const getCategoryList = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const response = await categoryList()
        setListCategory(response.data)
    }

    const getSubCategoryList = async (id) => {
        
        const response = await subCategoryList(id)
        setListSubCategory(response.data)
    }

    useEffect(() => {
        const user = getInitialUser()
        setDataUser(user)
        setIsMounted(true)
    }, [])

    useEffect(() => {
        handleHome()
    }, [])

    useEffect(() => {
        getStatusList()
        getCategoryList()
    }, [isMounted])

    // useEffect(() => {
    //     if (!selectedCategory) {
    //         return;
    //     }
    //     getSubCategoryList(selectedCategory)
    // }, [selectedCategory])

    const filteredPosts = main.filter((post) => {
        const matchesSearch = inputSearch == "" || 
        post.title.toLowerCase().includes(inputSearch.toLowerCase());

        const matchesCategory = selectedCategory == "" || 
        post.category == selectedCategory

        const matchesSubCategory = selectedSubCategory == "" || 
        post.sub_category == selectedSubCategory

        const matchesStatus = selectedStatus == "" || 
        post.status_post == selectedStatus

        return matchesSearch && matchesCategory && matchesStatus && matchesSubCategory;
    })

    useEffect(() => {
        filteredPosts
    }, [inputSearch, selectedCategory, selectedStatus, selectedSubCategory])






    if (!isMounted) {return <div className={styles.loading}><p className={styles.loadingP}>...Завантаження сторінки</p></div>}

    return (<>
    
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>
    <div className={styles.upPart}>
            {dataUser.id ? (<img src={dataUser.avatar} className={styles.avatar}/>) : (<div className={styles.notAvatar}><p>?</p></div>)}
            {/* <p className={styles.name}>{dataUser.name}</p> */}
            <input
            className={styles.inputSearch}
                type="text"
                placeholder="Пошук"
                value={inputSearch}
                onChange={(e) => setInputSearch(e.target.value)}
            />
    </div>

    <div className={styles.centerPart}>
        <div onClick={() => setConfigureSearch(!configureSearch)} className={styles.configureSearch}>
            <p className={styles.configureSearchP}>Детальний пошук</p>
        </div>
        <div className={styles.datailSearch}>
            <div className={styles.statusSearch} onClick={() => {if (searchButton == "status") {setSearchButton("")} if (searchButton !== "status") {setSearchButton("status")}}}>
                <input 
                    type="text"
                    placeholder="Статус"
                    value={status}
                    onChange={(e) => setStatus(e.target.value)}
                /> 
            </div>
            <div className={styles.categorySearch} onClick={() => {if (searchButton == "category") {setSearchButton("")} if (searchButton !== "category") {setSearchButton("category")}}}>
                <input 
                    type="text"
                    placeholder="Категорія"
                    value={category}
                    onChange={(e) => setCategory(e.target.value)}
                />        
            </div>
            <div className={styles.subCategorySearch} onClick={() => {if (searchButton == "subCategory") {setSearchButton("")} if (searchButton !== "subCategory") {setSearchButton("subCategory")}}}>
                <input 
                    type="text"
                    placeholder="Під категорія"
                    disabled={!selectedCategory}
                    value={subCategory}
                    onChange={(e) => setSubCategory(e.target.value)}
                /> 
            </div>
        </div>
    </div>

    {searchButton === "status" && 
        <div className={styles.listStatus}>
            {listStatus ? (
                listStatus.map((st) => (
                    <div key={st.id} onClick={() => {setStatus(st.name); setSelectedStatus(st.name);}} className={styles.choose}>
                        <p>{st.name}</p>
                    </div>
                ))
            ) : (<div><p>...Завантаження</p></div>)}
        </div>
    }

    {searchButton === "category" && 
        <div className={styles.categoryResults}>
            {listCategory?.filter(cat => cat.name.toLowerCase().includes(category.toLowerCase())).map(cat => (
                <div key={cat.id} onClick={() => {setSelectedCategory(cat.name); setCategory(cat.name); setSearchButton("subCategory"); getSubCategoryList(cat.id);}} className={styles.choose}>
                    {cat.name}
                </div>
            ))}
        </div>
    }

    {searchButton === "subCategory" && subCategoryList && 
        <div className={styles.subCategoryResults}>
            {listSubCategory?.filter(cat => cat.name.toLowerCase().includes(subCategory.toLowerCase())).map(cat => (
                <div key={cat.id} onClick={() => {setSelectedSubCategory(cat.id); setSubCategory(cat.name); setSearchButton("");}} className={styles.choose}>
                    {cat.name}
                </div>
            ))}
        </div>
    }

    {/* <div className={styles.addPost}>+</div> */}
    

    {/* --------- Пости */}
    <div className={styles.dounPart}>
        <Link href={"post/create"}>
        <div className={styles.addPost}>
             <p>+</p>
        </div>
    </Link>
        {main.length ? (
            filteredPosts.map((post) => (
                <div className={styles.post} key={post.id}>
                    <Link href={`post/${post.id}`}>
                        <div className={styles.nameStatus}>
                            <div className={styles.nameAvatar}>
                                <img className={styles.userAvatar} src={post.user_avatar} alt="avatar"/>
                                <p className={styles.name}>{post.user_name}</p>
                            </div>
                            <p className={styles.status}>{post.status_post}</p>
                        </div>

                        <div className={styles.contents}>
                            <p className={styles.title}>{post.title}</p>
                            <div className={styles.categoryDiv}>
                                { post.category ? <p className={styles.category}>{post.category}</p> : <p className={styles.category}>Не визначенно</p>}
                                { post.sub_category ? <p className={styles.subCategory}>{post.sub_category}</p> : <p className={styles.subCategory}>Не визначенно</p>}
                            </div>
                        </div>
                        <div className={styles.rating}>
                            <div className={styles.calculatedDiv}>
                                <div className={styles.calculated}>
                                    <img 
                                    src={post.liked_by.includes(dataUser.id) ? "/heart_on.WebP" : "/heart_off.WebP"} 
                                    width="30" 
                                    className={styles.likeIcon}
                                />
                                    <span className={styles.calculatedSpan}>{post.likes_count ? post.likes_count : "0"}</span>  
                                </div>
                                <div className={styles.calculated}>
                                    <img 
                                    src="/comment.WebP"
                                    width="30" 
                                    className={styles.commentIcon}/>
                                    <span className={styles.calculatedSpan}>{post.comments_count ? post.comments_count : "0"}</span>
                                </div>
                            </div>
                            <div className={styles.notCalculated}>
                                <img 
                                src={post.saved_by.includes(dataUser.id) ? "/saved_on.WebP" : "/saved_off.WebP"} 
                                width="30" 
                                className={styles.saveIcon}
                            />
                            </div>
                        </div>
                    </Link>
                </div>
            ))
        ) : (
            <div className={styles.loading}><p>Вміст завантажується</p></div>
        )}
    </div>
</>)
}