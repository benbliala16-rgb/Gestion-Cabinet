<?php

$cnx = mysqli_connect('localhost','root','','ma_base')
$req = 'SELECT * FROM patient'
$res = mysqli_query($cnx,$req)
if(mysqli_num_rows($res) > 0){
    echo"<table border='1'>";
    while $t = mysqli_fetch_array($res){
        echo"<tr>";
        echo"<td>".$t['num']."</td>";
        echo"<td>".$t['nom']."</td>";
        echo"<td>".$t['naiss']."</td>";
        echo"</tr>";
    }
    echo"</table>";
    
}
else{
    echo"affichage echoué!";
}
mysqli_close($cnx);
?>




