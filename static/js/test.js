function Like(slug,pk){
    var element = document.getElementById("like");
    $.get(`/like/${slug}/${pk}`).then(response => {
        if(response['responce'] === 'liked'){
            element.className = "fa fa-heart";
        }else{
            element.className = "fa fa-heart-o";
        }
        
    })
}