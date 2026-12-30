'use client'

import styles from './page.module.css'
import { useState, useEffect, useRef } from 'react'
import axios from 'axios'
import { getInitialUser, postCreate, categoryList, subCategoryList, statusList } from '@/app/lib/actions'
import Link from 'next/link'
import { useRouter } from 'next/navigation';
import { useImmer } from 'use-immer'

export default function Page() {
    const router = useRouter()
    const [isMounted, setIsMounted] = useState(false);
    const [dataUser, setDataUser] = useState({ id: "", name: "", email: "", created: "" })
    const [title, setTitle] = useState("");
    const [content, setContent] = useState("");
    const [category, setCategory] = useState("")
    const [status, setStatus] = useState("")
    const [subCategory, setSubCategory] = useState("")
    const [selectedCategory, setSelectedCategory] = useState("")
    const [selectedStatus, setSelectedStatus] = useState("")
    const [selectedSubCategory, setSelectedSubCategory] = useState("")
    const [listCategory, setListCategory] = useState([])
    const [listStatus, setListStatus] = useState([])
    const [listSubCategory, setListSubCategory] = useState([])
    const [searchButton, setSearchButton] = useState("")

    const textareaRef = useRef(null);

    // const handleDetailData = async (event) => {
    //         if (event && event.preventDefault) {
    //     event.preventDefault();
    //         }
    //         const user_id = id
    //         const response = await userDetailData(user_id)
    //         if (response.status == 200) {
    //             setDetailData(response.data)
    //             console.log("Дані отримано")
    //         }
    //     }
    
    //     useEffect(() => {
    //         if (dataUser.id) {
    //             handleDetailData()
    //         }
    //     }, [])

    const handleCreatedPost = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const data_post = {
            user: dataUser.id,
            title: title,
            content: content,
            sub_category: selectedSubCategory,
            status_post: selectedStatus,
        }
        const response = await postCreate(data_post)
        if (response.status == 200) {
            router.push("/profile")
        }
    }

    const handleCategory = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const response = await categoryList()
        if (response.status == 200) {
            setListCategory(response.data)
        }
    }

    const handleSubCategory = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    if (!category) {
                console.log("Категорія ще не вибрана, запит скасовано");
                return;
    }
    const categoryId = parseInt(selectedCategory)
        const response = await subCategoryList(categoryId)
        if (response.status == 200) {
            setListSubCategory(response.data)
        }
        // if (response.status == 400) {

        // }
    }

    const handleStatus = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const response = await statusList()
        if (response.status == 200) {
            setListStatus(response.data)
        }
    }

    useEffect(() => {
        handleCategory()
    }, [])

    useEffect(() => {
        handleSubCategory()
    }, [selectedCategory])

    useEffect(() => {
        handleStatus()
    }, [])

    useEffect(() => {
        setIsMounted(true);
        const user = getInitialUser(); 
        setDataUser(user);
    }, []);

    // Якщо ми ще не в браузері — не рендеримо контент, що залежить від ID
    if (!isMounted) {return <div className={styles.loading}><p className={styles.loadingP}>...Завантаження сторінки</p></div>}

    

  const handleInput = (e) => {
    const element = textareaRef.current;
    if (element) {
      // Скидаємо висоту, щоб scrollHeight розрахувався правильно
      element.style.height = 'auto';
      // Встановлюємо нову висоту на основі контенту
      element.style.height = `${element.scrollHeight}px`;
    }
  };

    return (
        <>
        <link href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap" rel="stylesheet"></link>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>
        {dataUser.id ? (
        <>
        <div className={styles.nameDate}>
                <img src={dataUser.avatar} className={styles.avatar}/>
                <p className={styles.name}>{dataUser.name}</p>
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
                            <div key={cat.id} onClick={() => {setSelectedCategory(cat.id); setCategory(cat.name); setSearchButton("subCategory");}} className={styles.choose}>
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

                {/* інпути будуть зверху а знизу буде вікно з всіма статусами, так як і на головній сторінка */}

                <div className={styles.main}>
        <div className={styles.title}>
            <textarea
            className={styles.titleInput}
            ref={textareaRef}
            onInput={handleInput}
            rows={1}
            value={title}
            onChange={(e) => {setTitle(e.target.value)}}
            placeholder='Заголовок'
    />
        </div>
        <div className={styles.content}>
            <textarea className={styles.contentInput}
            ref={textareaRef}
            onInput={handleInput}
            rows={1}
            placeholder="Вміст"
            value={content}
            onChange={(e) => {setContent(e.target.value)}}
            />
        </div>
        <div>
            <button onClick={handleCreatedPost} className={styles.buttonCreate}>Створити</button>
        </div>
        </div>
        </>
        ) : (
            <>
            <div className={styles.screenNotAccount}>
                <p>Потрібно увійти в акаунт щоб додавати контент</p>
                <div className={styles.notAccountButton}>
                    <button className={styles.buttonNotAccount} onClick={() => router.push("/profile/login")}>Увійти</button>
                    <button className={styles.buttonNotAccount} onClick={() => router.push("/profile/register")}>Зареєструватися</button>
                </div>
            </div>
            </>
        )}
        </>
    )}