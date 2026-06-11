//this code explains binary search algorithm
//binary search is a searching algorithm that works on sorted arrays.It can be used for varoiys problems such as book allocation,aggressive cows etc with some modificaations.
//for binary search most important thing is to find the mid element and then comapre the rest of the elements with it 
class binarysearch{
    public static int BinarySearch(int[] arr,int target){
        int start =0;
        int end = arr.length-1;
        while(start<=end){
            //mid is defined here because for the eachs step new mid has to created and start and end are outside because they should store the current updated value
            int mid = start + (end-start)/2;
            if(arr[mid] == target){ // this  is condition where we find the element 
                return mid;
            }
            else if(arr[mid] < target){
                start = mid + 1;  // this check the left side from the mid element
                
            }
            else{
                end = mid - 1;// this check the right side from the mid element 
            }
        }
       return -1;
    }
    public static void main(String[] args){
        int[] arr = {1,2,3,4,5,6};
        int target = 1;
        int result = BinarySearch(arr, target);
        System.out.println("Element found at index: " + result);
    }
}